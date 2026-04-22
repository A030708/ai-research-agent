import os
from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="YOUR_OPENROUTER_KEY"
)

response = client.chat.completions.create(
    model="deepseek/deepseek-chat:free",
    messages=[{"role": "user", "content": "Say hello in 1 line"}]
)

print("Response:", response.choices[0].message.content)
