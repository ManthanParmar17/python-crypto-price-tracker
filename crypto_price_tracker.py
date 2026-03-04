import requests

url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"

response = requests.get(url)

data = response.json()

btc = data["bitcoin"]["usd"]
eth = data["ethereum"]["usd"]

print("Bitcoin Price: $", btc)
print("Ethereum Price: $", eth)