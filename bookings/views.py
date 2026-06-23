from django.shortcuts import render, redirect
from .forms import BookingForm
from fertilizers.models import Fertilizer

def book_fertilizer(request):

    fertilizers = Fertilizer.objects.all()
    form = BookingForm()

    if request.method == "POST":
        form = BookingForm(request.POST)

        if form.is_valid():

            booking = form.save()

            fertilizer = booking.fertilizer
            fertilizer.quantity -= booking.quantity
            fertilizer.save()

            return redirect('/')

    return render(request, "booking.html", {
        "form": form,
        "fertilizers": fertilizers
    })
from bookings.models import Booking

def booking_status(request):

    bookings = Booking.objects.all()

    return render(request,"booking_status.html",{
        "bookings":bookings
    })

