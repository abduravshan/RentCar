from django import forms
from apps.models import Car, CarImage

class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ["name", "price_per_day"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Car name"}),
            "price_per_day": forms.NumberInput(attrs={"step": "0.01", "placeholder": "Price per day"}),
        }

class CarImageForm(forms.ModelForm):
    class Meta:
        model = CarImage
        fields = ["car", "image"]
        widgets = {
            "car": forms.Select(),
            "image": forms.FileInput(),
        }
