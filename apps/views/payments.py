from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from decimal import Decimal

from apps.forms import PaymentForm
from apps.models import Booking, Payment
@login_required
def payment_view(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id, user=request.user)

    if request.method == "POST":
        form = PaymentForm(request.POST)
        if form.is_valid():
            amount = form.cleaned_data["amount"]
            if booking.total != amount:
                messages.error(request, "To‘lov miqdori booking summasiga teng bo‘lishi kerak!")
                return redirect("payment", booking_id=booking.id)

            # simulate payment success
            payment = Payment.objects.create(
                booking=booking,
                user=request.user,
                card_number=form.cleaned_data["card_number"],
                card_expiry=form.cleaned_data["card_expiry"],
                card_cvc=form.cleaned_data["card_cvc"],
                amount=amount,
                is_successful=True
            )
            messages.success(request, f"To‘lov muvaffaqiyatli amalga oshirildi! Amount: {amount} UZS")
            return redirect("booking_list")
    else:
        form = PaymentForm(initial={"amount": booking.total})

    return render(request, "payment.html", {"form": form, "booking": booking})
