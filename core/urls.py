from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("cars", views.CarModelViewSet)



urlpatterns = [
    # path("api/cars-list/", views.CarsListApiView.as_view(), name="list-car"),
    # path("api/cars-detail/<int:pk>/", views.CarDetailApiView.as_view(), name="detail-car"),
    path("api/car2/",include(router.urls), name="car-view2"),


]
