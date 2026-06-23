from django.shortcuts import render, redirect
from .forms import FarmerForm

def farmer_register(request):
    form = FarmerForm()

    if request.method == 'POST':
        form = FarmerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')

    return render(request, 'farmer_register.html', {'form': form})