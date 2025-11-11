from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from farmers.models import Crop
from .models import Offer

@login_required
def browse_crops(request):
    crops = Crop.objects.all()
    return render(request, 'buyers/browse.html', {'crops': crops})

@login_required
def send_offer(request, crop_id):
    crop = get_object_or_404(Crop, id=crop_id)
    if request.method == 'POST':
        price = request.POST.get('offered_price')
        message = request.POST.get('message')
        Offer.objects.create(buyer=request.user, crop=crop, offered_price=price, message=message)
        return redirect('browse_crops')
    return render(request, 'buyers/send_offer.html', {'crop': crop})
