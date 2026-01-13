from django.db.models import Model, ForeignKey, DateField, DecimalField, CASCADE, DateTimeField
from decimal import Decimal
from apps.models import User
from apps.models.cars import Car


class Booking(Model):
    user = ForeignKey(User, related_name="bookings", on_delete=CASCADE)
    car = ForeignKey(Car, related_name="bookings", on_delete=CASCADE)
    date_from = DateField()
    date_to = DateField()
    total = DecimalField(max_digits=12, decimal_places=2, default=Decimal(0))

    created_at = DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.name} - {self.car.name}"