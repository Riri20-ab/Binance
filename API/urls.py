
from django.urls import path
from .views import kucoin_price

urlpatterns = [
    path("kucoin-price/", kucoin_price),
]
