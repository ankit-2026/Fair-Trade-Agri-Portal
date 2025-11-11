from django.urls import path
from . import views

urlpatterns = [
    path('rates/', views.market_rates, name='market_rates'),
]
