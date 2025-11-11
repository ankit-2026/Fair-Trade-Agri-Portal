from django.urls import path
from . import views

urlpatterns = [
    path('browse/', views.browse_crops, name='browse_crops'),
    path('offer/<int:crop_id>/', views.send_offer, name='send_offer'),
]
