import requests

url = "https://api.coingecko.com/api/v3/coins/markets"
params = {"vs_currency": "usd", "ids": "bitcoin,ethereum,solana"}

try:
    r = requests.get(url, params =params, timeout=10)
    r.raise_for_status()
    data = r.json()
    print(type(data))
    print(data[0])
except requests.RequestException as e:
    print("Request failed:", e)
else:
    for coin in data:
        print(coin["id"], coin["current_price"], coin["high_24h"], coin["low_24h"], coin["total_volume"])




    