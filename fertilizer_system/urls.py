"""
URL configuration for fertilizer_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from dashboard.views import home
from farmers.views import farmer_register
from bookings.views import book_fertilizer
from dealers.views import dealer_dashboard
from dealers.views import approve_booking
from dashboard.views import government_dashboard
from accounts.views import login_view, logout_view
from bookings.views import booking_status
from dealers.views import dealer_register


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('farmer-register/', farmer_register, name='farmer_register'),
    path('book-fertilizer/', book_fertilizer, name='book_fertilizer'),
    path('dealer-dashboard/', dealer_dashboard, name='dealer_dashboard'),
    path('approve-booking/<int:booking_id>/', approve_booking),
    path('government-dashboard/', government_dashboard),
    path('login/', login_view),
path('logout/', logout_view),
path('booking-status/', booking_status),
path('dealer-register/', dealer_register),
]