from django import forms
from apps.models import Payment

class PaymentForm(forms.Form):
    card_number = forms.CharField(max_length=16, label="Card Number")
    card_expiry = forms.CharField(max_length=5, label="Expiry (MM/YY)")
    card_cvc = forms.CharField(max_length=3, label="CVC")
    amount = forms.DecimalField(max_digits=12, decimal_places=2, label="Amount")
