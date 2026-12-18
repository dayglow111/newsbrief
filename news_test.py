import os
import requests
from datetime import datetime, timedelta, timezone

#API_KEY = os.getenv("NEWSAPI_KEY")
URL = "https://newsapi.org/v2/top-headlines"


def load_countries():
    with open("config.txt", "r", encoding="utf-8") as file:
        return [
            line.strip().lower()
            for line in file
            if line.strip() and not line.strip().startswith("#")
        ]


def filter_recent_articles(articles):
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(hours=48)

    recent_articles = []

    for article in articles:
        published = article.get("publishedAt")

        if not published:
            continue

        published_time = datetime.fromisoformat(
            published.replace("Z", "+00:00")
        )

        if cutoff <= published_time <= now:
            recent_articles.append(article)

    return recent_articles


def collect_news(country):

    params = {
        "country": country,
        "pageSize": 100,
        "apiKey": API_KEY
    }

    response = requests.get(URL, params=params, timeout=20)

    print("\nHTTP Status:", response.status_code)

    data = response.json()

    if data.get("status") == "ok":

        articles = data.get("articles", [])
        recent_articles = filter_recent_articles(articles)

        print("=" * 50)
        print("Country:", country.upper())
        print("Total Results:", data.get("totalResults"))
        print("Retrieved:", len(articles))
        print("Within 48 Hours:", len(recent_articles))
        print("=" * 50)

        for article in recent_articles:
            print("-" * 50)
            print("Title:", article.get("title"))
            print("Source:", article.get("source", {}).get("name"))
            print("Published:", article.get("publishedAt"))
            print("URL:", article.get("url"))

    else:
        print("API Error:", data)


def main():

    countries = load_countries()

    for country in countries:
        collect_news(country)


if __name__ == "__main__":
    main()
