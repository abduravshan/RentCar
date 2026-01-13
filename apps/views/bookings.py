from decimal import Decimal
from datetime import date
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from apps.forms import RegisterForm, LoginForm, BookingForm
from apps.models import Car, CarImage, Booking
@login_required
def booking_create(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            date_from = form.cleaned_data["date_from"]
            date_to = form.cleaned_data["date_to"]
            days = (date_to - date_from).days
            if days <= 0:
                messages.error(request, "Sanalar oralig‘i noto‘g‘ri!")
                return redirect("booking_create", car_id=car.id)
            total = Decimal(days) * car.price_per_day
            Booking.objects.create(
                user=request.user,
                car=car,
                date_from=date_from,
                date_to=date_to,
                total=total,
            )
            messages.success(request, f"Booking yaratildi! Umumiy: {total} UZS")
            return redirect("booking_list")
    else:
        form = BookingForm()
    return render(request, "createBookings.html", {"form": form, "car": car})


@login_required
def booking_list(request):
    if request.user.is_staff:
        bookings = Booking.objects.all()
    else:
        bookings = Booking.objects.filter(user=request.user)
    return render(request, "bookings.html", {"bookings": bookings})