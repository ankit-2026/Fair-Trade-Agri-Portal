from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Crop

@login_required
def farmer_dashboard(request):
    crops = Crop.objects.filter(farmer=request.user)
    return render(request, 'farmers/dashboard.html', {'crops': crops})

@login_required
def add_crop(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        quantity = request.POST.get('quantity')
        expected_price = request.POST.get('expected_price')
        Crop.objects.create(farmer=request.user, name=name, quantity=quantity, expected_price=expected_price)
        return redirect('farmer_dashboard')
    return render(request, 'farmers/add_crop.html')
