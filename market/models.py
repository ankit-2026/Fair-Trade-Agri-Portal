from django.db import models

class MarketRate(models.Model):
    crop_name = models.CharField(max_length=100)
    average_price = models.DecimalField(max_digits=10, decimal_places=2)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.crop_name} - ₹{self.average_price}"
