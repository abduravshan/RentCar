from apps.views.accaunts import register_view,login_view,me_view,logout_view
from apps.views.bookings import booking_create,booking_list
from apps.views.cars import car_list,car_create
from apps.views.payments import payment_view


__all__ = (
    register_view,
    logout_view,
    login_view,
    me_view,
    booking_list,
    booking_create,
    car_list,
    car_create,
    payment_view
)
