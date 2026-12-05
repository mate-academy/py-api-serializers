from rest_framework import viewsets

from cinema.models import Actor, CinemaHall, Genre, Movie, MovieSession
from cinema.serializers import (
    ActorSerializer,
    CinemaHallSerializer,
    GenreSerializer,
    MovieListSerializer,
    MovieSerializer,
    MovieSessionsListSerializer,
    MovieSessionsSerializer,
)


class ActorsViewSet(viewsets.ModelViewSet):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer


class GenresViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer


class CinemaHallViewSet(viewsets.ModelViewSet):
    queryset = CinemaHall.objects.all()
    serializer_class = CinemaHallSerializer


class MoviesViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

    def get_queryset(self):
        queryset = self.queryset
        if self.action == "list":
            queryset = queryset.prefetch_related("genres", "actors")
        return queryset

    def get_serializer_class(self):
        if self.action == "list":
            return MovieListSerializer
        return MovieSerializer


# class MovieSessionsViewSet(viewsets.ModelViewSet):
#     queryset = MovieSession.objects.all()
#     serializer_class = MovieSessionsSerializer

#     def get_queryset(self):
#         queryset = self.queryset
#         if self.action == "list":
#             queryset = queryset.prefetch_related()
#         return queryset

#     def get_serializer_class(self):
#         if self.action == "list":
#             return MovieSessionsListSerializer
#         return MovieSessionsSerializer


class MovieSessionsViewSet(viewsets.ModelViewSet):
    queryset = MovieSession.objects.all()
    serializer_class = MovieSessionsSerializer

    def get_queryset(self):
        queryset = self.queryset

        if self.action == "list":
            queryset = queryset.select_related("cinema_hall")

        return queryset

    def get_serializer_class(self):
        if self.action == "list":
            return MovieSessionsListSerializer

        return MovieSessionsSerializer
