import requests

symbol = input("Enter stock symbol: ")

api_key = "Q5LSXY6GQLUZRFDI"

url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={symbol}&apikey={api_key}"

response = requests.get(url)
data = response.json()

price = data["Global Quote"]["05. price"]

print("Stock:", symbol)
print("Price:", price)