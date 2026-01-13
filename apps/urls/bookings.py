from django.urls import path

from apps.views.bookings import booking_list, booking_create

urlpatterns = [
    path("bookings/", booking_list, name="booking_list"),
    path("bookings/create/<int:car_id>/", booking_create, name="booking_create"),
]
