from apps.urls.accaunts import urlpatterns as accounts
from apps.urls.bookings import urlpatterns as bookings
from apps.urls.cars import urlpatterns as cars
from apps.urls.payments import urlpatterns as payments

urlpatterns = accounts + bookings + cars + payments
