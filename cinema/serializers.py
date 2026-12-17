from rest_framework import serializers
from cinema import models


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Genre
        fields = ("id", "name")


class CinemaHallSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.CinemaHall
        fields = (
            "id", "name", "rows",
            "seats_in_row", "capacity"
        )


class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Actor
        fields = ("id", "first_name", "last_name", "full_name")


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Movie
        fields = (
            "id", "title", "description", "duration",
            "genres", "actors"
        )


class MovieListSerializer(serializers.ModelSerializer):
    genres = serializers.SlugRelatedField(
        many=True,
        read_only=True,
        slug_field="name",
    )
    actors = serializers.SlugRelatedField(
        many=True,
        read_only=True,
        slug_field="full_name",
    )

    class Meta:
        model = models.Movie
        fields = (
            "id",
            "title",
            "description",
            "duration",
            "genres",
            "actors",
        )


class MovieDetailSerializer(serializers.ModelSerializer):
    genres = GenreSerializer(many=True, read_only=True)
    actors = ActorSerializer(many=True, read_only=True)

    class Meta:
        model = models.Movie
        fields = (
            "id", "title", "description",
            "duration", "genres", "actors"
        )


class MovieSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.MovieSession
        fields = ("id", "show_time", "movie", "cinema_hall")


class MovieSessionListSerializer(serializers.ModelSerializer):
    movie_title = serializers.CharField(
        source="movie.title",
        read_only=True
    )
    cinema_hall_name = serializers.CharField(
        source="cinema_hall.name",
        read_only=True
    )
    cinema_hall_capacity = serializers.IntegerField(
        source="cinema_hall.capacity",
        read_only=True
    )

    class Meta:
        model = models.MovieSession
        fields = ("id", "show_time",
                  "movie_title",
                  "cinema_hall_name",
                  "cinema_hall_capacity"
                  )


class MovieSessionDetailSerializer(serializers.ModelSerializer):
    movie = MovieListSerializer(read_only=True)
    cinema_hall = CinemaHallSerializer(read_only=True)

    class Meta:
        model = models.MovieSession
        fields = (
            "id",
            "show_time",
            "movie",
            "cinema_hall",
        )
