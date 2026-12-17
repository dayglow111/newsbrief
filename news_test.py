import os
import requests
from datetime import datetime, timedelta, timezone

API_KEY = os.getenv("NEWSAPI_KEY")

def load_countres():
    countries = []



url = "https://newsapi.org/v2/top-headlines"

params = {
    "countries": os.countries,
    "pageSize": 100,
    "sortBy": "publishedAt",
    "apiKey": API_KEY
}

response = requests.get(url, params=params, timeout=20)

print("HTTP Status:", response.status_code)

data = response.json()

if data["status"] == "ok":
    print("Total Results:", data["totalResults"])

    for article in data["articles"]:
        print("-" * 50)
        print("Title:", article["title"])
        print("Source:", article["source"]["name"])
        print("Published:", article["publishedAt"])
        print("URL:", article["url"])
else:
    print(data)
