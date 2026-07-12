from django.db import models
class Price(models.Model):
    price = models.DecimalField(max_digits=20, decimal_places=2)
    symbol = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.symbol} - {self.price}"

class MarketStats(models.Model):
    symbol = models.CharField(max_length=20)
    last_price = models.DecimalField(max_digits=20, decimal_places=2)
    high = models.DecimalField(max_digits=20, decimal_places=2)
    low = models.DecimalField(max_digits=20, decimal_places=2)
    volume = models.DecimalField(max_digits=25, decimal_places=8)
    vol_value = models.DecimalField(max_digits=25, decimal_places=2)
    change_rate = models.DecimalField(max_digits=10, decimal_places=4)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.symbol} - {self.last_price} - {self.created_at}"
