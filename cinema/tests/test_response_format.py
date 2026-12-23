import datetime

from django.test import TestCase
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APIClient

from cinema.models import Actor, CinemaHall, Genre, Movie, MovieSession


class ResponseFormatTests(TestCase):
    def setUp(self) -> None:
        self.client = APIClient()
        self.drama = Genre.objects.create(name="Drama")
        self.actor = Actor.objects.create(
            first_name="Emma", last_name="Watson"
        )
        self.movie = Movie.objects.create(
            title="Harry Potter", description="Magic", duration=152
        )
        self.movie.genres.add(self.drama)
        self.movie.actors.add(self.actor)
        self.hall = CinemaHall.objects.create(
            name="Black", rows=20, seats_in_row=15
        )
        self.show_time = timezone.make_aware(
            datetime.datetime(2026, 6, 15, 12, 25)
        )
        self.session = MovieSession.objects.create(
            show_time=self.show_time, movie=self.movie, cinema_hall=self.hall
        )

    def add_movies_and_sessions(self, number: int) -> None:
        for index in range(number):
            movie = Movie.objects.create(
                title=f"Movie {index}", description="Text", duration=90
            )
            movie.genres.add(self.drama)
            movie.actors.add(self.actor)
            MovieSession.objects.create(
                show_time=self.show_time, movie=movie, cinema_hall=self.hall
            )

    def test_movie_list_returns_names(self) -> None:
        response = self.client.get("/api/cinema/movies/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            response.data,
            [
                {
                    "id": self.movie.id,
                    "title": "Harry Potter",
                    "description": "Magic",
                    "duration": 152,
                    "genres": ["Drama"],
                    "actors": ["Emma Watson"],
                }
            ],
        )

    def test_movie_detail_returns_full_objects(self) -> None:
        response = self.client.get(f"/api/cinema/movies/{self.movie.id}/")

        self.assertEqual(
            response.data["genres"],
            [{"id": self.drama.id, "name": "Drama"}],
        )
        self.assertEqual(
            response.data["actors"],
            [
                {
                    "id": self.actor.id,
                    "first_name": "Emma",
                    "last_name": "Watson",
                    "full_name": "Emma Watson",
                }
            ],
        )

    def test_create_movie_accepts_and_returns_ids(self) -> None:
        response = self.client.post(
            "/api/cinema/movies/",
            {
                "title": "Little Women",
                "description": "Sisters",
                "duration": 135,
                "genres": [self.drama.id],
                "actors": [self.actor.id],
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["genres"], [self.drama.id])
        self.assertEqual(response.data["actors"], [self.actor.id])
        movie = Movie.objects.get(title="Little Women")
        self.assertEqual(list(movie.actors.all()), [self.actor])

    def test_full_name_cannot_be_written(self) -> None:
        response = self.client.post(
            "/api/cinema/actors/",
            {
                "first_name": "Daniel",
                "last_name": "Radcliffe",
                "full_name": "Someone Else",
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["full_name"], "Daniel Radcliffe")

    def test_cinema_hall_shows_capacity(self) -> None:
        response = self.client.get(
            f"/api/cinema/cinema_halls/{self.hall.id}/"
        )

        self.assertEqual(response.data["capacity"], 300)

    def test_movie_session_list_has_only_required_fields(self) -> None:
        response = self.client.get("/api/cinema/movie_sessions/")

        self.assertEqual(
            response.data,
            [
                {
                    "id": self.session.id,
                    "show_time": "2026-06-15T12:25:00Z",
                    "movie_title": "Harry Potter",
                    "cinema_hall_name": "Black",
                    "cinema_hall_capacity": 300,
                }
            ],
        )

    def test_movie_session_detail_has_movie_and_hall(self) -> None:
        response = self.client.get(
            f"/api/cinema/movie_sessions/{self.session.id}/"
        )

        self.assertEqual(
            response.data["movie"],
            {
                "id": self.movie.id,
                "title": "Harry Potter",
                "description": "Magic",
                "duration": 152,
                "genres": ["Drama"],
                "actors": ["Emma Watson"],
            },
        )
        self.assertEqual(
            response.data["cinema_hall"],
            {
                "id": self.hall.id,
                "name": "Black",
                "rows": 20,
                "seats_in_row": 15,
                "capacity": 300,
            },
        )

    def test_create_and_update_movie_session_use_ids(self) -> None:
        payload = {
            "show_time": "2026-07-22T12:15:00Z",
            "movie": self.movie.id,
            "cinema_hall": self.hall.id,
        }
        created = self.client.post(
            "/api/cinema/movie_sessions/", payload, format="json"
        )
        session_id = created.data["id"]
        updated = self.client.put(
            f"/api/cinema/movie_sessions/{session_id}/",
            {**payload, "show_time": "2026-07-23T18:00:00Z"},
            format="json",
        )
        wrong_movie = self.client.post(
            "/api/cinema/movie_sessions/",
            {**payload, "movie": 999},
            format="json",
        )

        self.assertEqual(created.status_code, status.HTTP_201_CREATED)
        self.assertEqual(created.data["movie"], self.movie.id)
        self.assertEqual(updated.status_code, status.HTTP_200_OK)
        self.assertEqual(updated.data["show_time"], "2026-07-23T18:00:00Z")
        self.assertEqual(
            wrong_movie.status_code, status.HTTP_400_BAD_REQUEST
        )
        self.assertEqual(MovieSession.objects.count(), 2)

    def test_number_of_queries_does_not_grow(self) -> None:
        self.add_movies_and_sessions(5)

        with self.assertNumQueries(3):
            self.client.get("/api/cinema/movies/")
        with self.assertNumQueries(1):
            self.client.get("/api/cinema/movie_sessions/")
        with self.assertNumQueries(3):
            self.client.get(f"/api/cinema/movie_sessions/{self.session.id}/")
