from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from apps.models import Car


def car_list(request):
    cars = Car.objects.prefetch_related("images").all()
    return render(request, "carListing.html", {"cars": cars})


@user_passes_test(lambda u: u.is_staff)
def car_create(request):
    if request.method == "POST":
        name = request.POST.get("name")
        price_per_day = request.POST.get("price_per_day")
        if name and price_per_day:
            Car.objects.create(name=name, price_per_day=Decimal(price_per_day))
            messages.success(request, "Car yaratildi!")
            return redirect("car_list")
    return render(request, "addCar.html")

