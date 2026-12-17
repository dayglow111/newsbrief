from google import genai

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Hello! Introduce yourself briefly."
)

print(response.text)

print("\nToken usage:")
print(response.usage_metadata)
