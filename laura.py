import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

with open("agent.md", "r", encoding="utf-8") as f:
    instructions = f.read()

response = client.responses.create(
    model="openai/gpt-oss-20b",
    instructions=instructions,
    input="Hello Laura. Introduce yourself and tell me what you can help me with."
)

print(response.output_text)
