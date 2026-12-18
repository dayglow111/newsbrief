import json
from google import genai

client = genai.Client()


# 뉴스 데이터 불러오기
with open("data/news.json", "r", encoding="utf-8") as file:
    news_data = json.load(file)


# Gemini에 전달
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=f"""
    Sort the headlines and summarize in Korean.

    News data:
    {json.dumps(news_data, ensure_ascii=False)}
    """
)

with open("data/summary.json", "w", encoding="utf-8") as file:
    json.dump(summary_data, file, ensure_ascii=False, indent=4)

print(response.text)

print("\nToken usage:")
print(response.usage_metadata)
