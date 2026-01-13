from django.urls import path

from apps.views.cars import car_list, car_create
urlpatterns=[
path("", car_list, name="car_list"),
path("cars/create/", car_create, name="car_create")]