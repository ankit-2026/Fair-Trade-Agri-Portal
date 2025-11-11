from django.contrib import admin
from .models import MarketRate

@admin.register(MarketRate)
class MarketRateAdmin(admin.ModelAdmin):
    list_display = ('crop_name', 'average_price', 'last_updated')
