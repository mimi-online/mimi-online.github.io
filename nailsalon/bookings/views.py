from django.shortcuts import render, redirect
from .forms import BookingForm
from .models import Booking

def index(request):
    return render(request, "index.html")

def login(request):
    return render(request, "registration/login.html")

def book_service(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.customer = request.user
            booking.save()
            return redirect("booking_confirmation", booking_id=booking.id)
    else:
        form = BookingForm()
    return render(request, "book_service.html", {"form": form})

def booking_confirmation(request, booking_id):
    booking = Booking.objects.get(id=booking_id)
    return render(request, "confirmation.html", {"booking": booking})
