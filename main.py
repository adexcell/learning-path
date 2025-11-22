import requests
import json


request = requests.get("https://api.coinlore.net/api/tickers/?start=100&limit=100")

with open("data.json", "w") as file:
    json.dump(request.json(), file)