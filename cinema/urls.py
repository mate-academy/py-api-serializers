from rest_framework import routers

from cinema.views import (
    ActorsViewSet,
    GenresViewSet,
    CinemaHallViewSet,
    MovieSessionsViewSet,
    MoviesViewSet,
)

router = routers.DefaultRouter()
router.register("actors", ActorsViewSet)
router.register("genres", GenresViewSet)
router.register("cinema_halls", CinemaHallViewSet)
router.register("movies", MoviesViewSet)
router.register("movie_sessions", MovieSessionsViewSet)


urlpatterns = router.urls
