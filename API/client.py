# import requests
#
# url = "https://api.binance.com/api/v3/ticker/price"
# params = {
#     "symbol": "BTCUSDT",
# }
# response = requests.get(url,params=params)
# data = response.json()
#
# print("status code:",response.status_code)
# print("data:",data)
# print("bitcoin price:",data["price"])

# import requests
# import json
# url = "https://api.kucoin.com/api/v1/market/orderbook/level1"
# params = {"symbol": "BTC-USDT"}
#
# try:
#     response = requests.get(url, params=params)
#     if response.status_code == 200:
#         data = response.json()
#         print(json.dumps(data, indent=4))
#         price = data.get("data", {}).get("price")
#         print(f"\nFinal Price: {price}")
#     else:
#         print("Error: Response is not JSON.")
#
# except Exception as e:
#     print(f"Error : {e}")





