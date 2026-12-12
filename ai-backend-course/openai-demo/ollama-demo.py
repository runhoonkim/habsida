# install Ollama, then pull a model once
# pip install ollama
# ollama serve
# ollama pull llama3.1

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",   # unused, but the SDK requires a non-empty value
)

response = client.chat.completions.create(
    model="llama3.1",
    messages=[{"role": "user", "content": "Explain what a REST API is in two sentences."}],
)
print(response.choices[0].message.content)
