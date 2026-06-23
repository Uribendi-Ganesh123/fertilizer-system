from django.shortcuts import render, redirect
from fertilizers.models import Fertilizer
from bookings.models import Booking
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Dealer



# Dealer dashboard page
@login_required
def dealer_dashboard(request):

    fertilizers = Fertilizer.objects.all()
    bookings = Booking.objects.all()

    return render(request, "dealer_dashboard.html", {
        "fertilizers": fertilizers,
        "bookings": bookings
    })


# Approve booking
def approve_booking(request, booking_id):

    booking = Booking.objects.get(id=booking_id)
    fertilizer = booking.fertilizer

    # Check if enough stock is available
    if fertilizer.quantity >= booking.quantity:

        fertilizer.quantity -= booking.quantity
        fertilizer.save()

        booking.status = "Approved"
        booking.save()

    else:
        booking.status = "Rejected"
        booking.save()

    return redirect('/dealer-dashboard/')
def dealer_register(request):

    if request.method == "POST":

        name = request.POST['name']
        shop_name = request.POST['shop_name']
        phone = request.POST['phone']
        state = request.POST['state']
        district = request.POST['district']

        Dealer.objects.create(
            name=name,
            shop_name=shop_name,
            phone=phone,
            state=state,
            district=district
        )

        return redirect('/')

    return render(request, 'dealer_register.html')
