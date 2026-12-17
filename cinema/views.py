from rest_framework import viewsets
from cinema import serializers, models
from cinema.serializers import (
    MovieSerializer, MovieListSerializer,
    MovieDetailSerializer,
    MovieSessionListSerializer, MovieSessionSerializer,
    MovieSessionDetailSerializer)


class GenreViewSet(viewsets.ModelViewSet):
    queryset = models.Genre.objects.all()
    serializer_class = serializers.GenreSerializer


class ActorViewSet(viewsets.ModelViewSet):
    queryset = models.Actor.objects.all()
    serializer_class = serializers.ActorSerializer


class CinemaHallViewSet(viewsets.ModelViewSet):
    queryset = models.CinemaHall.objects.all()
    serializer_class = serializers.CinemaHallSerializer


class MovieViewSet(viewsets.ModelViewSet):
    queryset = models.Movie.objects.all()
    serializer_class = serializers.MovieSerializer

    def get_serializer_class(self):
        if self.action == "list":
            return MovieListSerializer
        if self.action == "retrieve":
            return MovieDetailSerializer
        return MovieSerializer


class MovieSessionViewSet(viewsets.ModelViewSet):
    queryset = models.MovieSession.objects.all()
    serializer_class = serializers.MovieSessionSerializer

    def get_serializer_class(self):
        if self.action == "list":
            return MovieSessionListSerializer
        if self.action == "retrieve":
            return MovieSessionDetailSerializer
        return MovieSessionSerializer
