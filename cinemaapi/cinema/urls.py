from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ReservationViewSet, ShowViewSet
from .service_types_views import movie_catalog_detail, movie_catalog_list_create
from .reservation_services_views import Reservation_event_list_create, Reservation_event_detail

router = DefaultRouter()
router.register(r"marcas", ShowViewSet, basename="marcas")
router.register(r"vehiculos", ReservationViewSet, basename="vehiculos")

urlpatterns = [
    # Mongo
    path("movie_catalog/", movie_catalog_list_create),
    path("movie_catalog//", movie_catalog_detail),
    path("Reservation_event/", Reservation_event_list_create),
    path("Reservation_event//", Reservation_event_detail),
]

urlpatterns += router.urls