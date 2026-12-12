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
