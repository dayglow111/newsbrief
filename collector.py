import os
import json
import requests

from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NEWSAPI_KEY")
URL = "https://newsapi.org/v2/everything"
OUTPUT_FILE = "data/news.json"

PAGE_SIZE = 100
HOURS = 24

# 검색 대상 키워드
SEARCH_QUERY = (
    "politics OR economy OR technology OR industry OR "
    "diplomacy OR society OR defense OR business"
)


def filter_recent_articles(articles):
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(hours=HOURS)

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


def collect_news():

    if not API_KEY:
        raise ValueError("NEWSAPI_KEY가 설정되지 않았습니다.")

    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(hours=HOURS)

    params = {
        "q": SEARCH_QUERY,
        "from": cutoff.strftime("%Y-%m-%dT%H:%M:%S"),
        "to": now.strftime("%Y-%m-%dT%H:%M:%S"),
        "sortBy": "publishedAt",
        "pageSize": PAGE_SIZE,
        "page": 1,
        "apiKey": API_KEY
    }

    all_articles = []

    # 첫 번째 요청
    response = requests.get(URL, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()

    if data.get("status") != "ok":
        print("API Error:", data)
        return []

    total_results = data.get("totalResults", 0)

    all_articles.extend(data.get("articles", []))

    print("=" * 50)
    print("Total Results:", total_results)
    print("Page 1:", len(data.get("articles", [])))
    print("=" * 50)

    # 추가 페이지 요청
    total_pages = (total_results + PAGE_SIZE - 1) // PAGE_SIZE

    for page in range(2, total_pages + 1):

        params["page"] = page

        response = requests.get(URL, params=params, timeout=30)
        response.raise_for_status()

        data = response.json()

        if data.get("status") != "ok":
            print("API Error:", data)
            break

        articles = data.get("articles", [])

        if not articles:
            break

        all_articles.extend(articles)

        print(f"Page {page}: {len(articles)} articles")

    # 최근 24시간 필터링
    recent_articles = filter_recent_articles(all_articles)

    # 필요한 항목만 추출
    result = []
    seen_urls = set()

    for article in recent_articles:

        url = article.get("url")

        if not url or url in seen_urls:
            continue

        seen_urls.add(url)

        result.append({
            "title": article.get("title"),
            "source": article.get("source", {}).get("name"),
            "publishedAt": article.get("publishedAt"),
            "url": url
        })

    print("=" * 50)
    print("Retrieved:", len(all_articles))
    print("Within 24 Hours:", len(recent_articles))
    print("After Deduplication:", len(result))
    print("=" * 50)

    return result


def save_news(articles):

    os.makedirs("data", exist_ok=True)

    news_data = {
        "articles": articles
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            news_data,
            file,
            ensure_ascii=False,
            indent=4
        )

    print("News saved to:", OUTPUT_FILE)


def main():

    articles = collect_news()
    save_news(articles)


if __name__ == "__main__":
    main()
```
