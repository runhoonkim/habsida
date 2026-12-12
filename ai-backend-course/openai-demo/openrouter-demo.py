import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # reads .env and populates os.environ

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],   # one key from openrouter.ai
)

response = client.chat.completions.create(
    model="anthropic/claude-opus-4-8",   # OpenRouter IDs look like "provider/model"
    messages=[{"role": "user", "content": "Explain what a REST API is in two sentences."}],
)
print(response.choices[0].message.content)

# Swapping models is now a one-line change:
model="openai/gpt-4o"                       # OpenAI's GPT
model="anthropic/claude-opus-4-8"           # Anthropic's Claude
model="google/gemini-2.0-flash-001"         # Google's Gemini
model="meta-llama/llama-3.3-70b-instruct"   # an open-weights Llama
