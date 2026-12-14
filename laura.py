import os
from pathlib import Path

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1",
)

instructions = Path(__file__).with_name("agent.md").read_text(encoding="utf-8")

response = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {"role": "system", "content": instructions},
        {"role": "user", "content": os.environ["LAURA_MESSAGE"]},
    ],
)

print(response.choices[0].message.content)
