from django.db import models
from accounts.models import User
from farmers.models import Crop

class Offer(models.Model):
    buyer = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'buyer'})
    crop = models.ForeignKey(Crop, on_delete=models.CASCADE)
    offered_price = models.DecimalField(max_digits=10, decimal_places=2)
    message = models.TextField(blank=True)
    date_sent = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Offer by {self.buyer.username} for {self.crop.name}"
