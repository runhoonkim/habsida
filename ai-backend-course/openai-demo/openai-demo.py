from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # reads .env and populates os.environ

client = OpenAI()  # reads OPENAI_API_KEY from the environment

MODEL = "gpt-4o"

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "user", "content": "Explain what a REST API is in two sentences."}
    ],
)

print(response.choices[0].message.content)

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are a concise assistant for an e-commerce backend. Answer in plain English."},
        {"role": "user", "content": "Summarize this order: 2x Coffee Mug ($12), 1x Kettle ($45)."},
    ],
)
print(response.choices[0].message.content)
