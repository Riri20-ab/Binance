import requests
from django.http import JsonResponse
from .models import MarketStats


def kucoin_price(request):
    url = "https://api.kucoin.com/api/v1/market/stats"
    params = {"symbol": "BTC-USDT"}

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()

        data = response.json()
        stats = data["data"]

        obj = MarketStats.objects.create(
            symbol="BTC-USDT",
            last_price=stats["last"],
            high=stats["high"],
            low=stats["low"],
            volume=stats["vol"],
            vol_value=stats["volValue"],
            change_rate=stats["changeRate"],
        )

        return JsonResponse({
            "success": True,
            "last_price": obj.last_price,
            "high": obj.high,
            "low": obj.low,
            "volume": obj.volume,
            "vol_value": obj.vol_value,
            "change_rate": obj.change_rate,
            "message": "Saved successfully"
        })

    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)})



