from django.db import models
from django.contrib.auth import get_user_model
from apps.models import Booking

User = get_user_model()

class Payment(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name="payment")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="payments")

    card_number = models.CharField(max_length=16)
    card_expiry = models.CharField(max_length=5)  # MM/YY format
    card_cvc = models.CharField(max_length=3)

    amount = models.DecimalField(max_digits=12, decimal_places=2)
    is_successful = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for Booking #{self.booking.id} - {self.amount} UZS"
