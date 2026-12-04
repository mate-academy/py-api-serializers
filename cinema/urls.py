from django.urls import path, include
from cinema.views import MovieViewSet, MovieSessionViewSet
from rest_framework import routers

app_name = "cinema"

router = routers.DefaultRouter()

router.register("movies", MovieViewSet)
router.register("movie_sessions", MovieSessionViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
