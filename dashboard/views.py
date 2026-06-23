from django.shortcuts import render
from farmers.models import Farmer
from fertilizers.models import Fertilizer
from bookings.models import Booking



def home(request):
    return render(request, "index.html")
def government_dashboard(request):

    total_farmers = Farmer.objects.count()
    total_fertilizers = Fertilizer.objects.count()
    total_bookings = Booking.objects.count()
    approved_bookings = Booking.objects.filter(status="Approved").count()

    return render(request, "government_dashboard.html", {
        "total_farmers": total_farmers,
        "total_fertilizers": total_fertilizers,
        "total_bookings": total_bookings,
        "approved_bookings": approved_bookings
    })
