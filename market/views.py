from django.shortcuts import render
from .models import MarketRate

def market_rates(request):
    rates = MarketRate.objects.all()
    return render(request, 'market/rates.html', {'rates': rates})
