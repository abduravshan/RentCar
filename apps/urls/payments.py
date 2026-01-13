from django.urls import path

from apps.views.payments import payment_view

urlpatterns = [
    path("payment/<int:booking_id>/", payment_view, name="payment"),
]
