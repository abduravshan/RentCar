
from django import forms
from apps.models import User, Booking
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["date_from", "date_to"]
        widgets = {
            "date_from": forms.DateInput(attrs={"type": "date"}),
            "date_to": forms.DateInput(attrs={"type": "date"}),
        }