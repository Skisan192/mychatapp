from fastapi import FastAPI, Request
import requests

app = FastAPI()

# 👇 Replace this with your own Groq API Key (paste your key inside the quotes)
import os
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    message = data.get("message", "")

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [{"role": "user", "content": message}]
    }

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers=headers,
        json=payload
    )

    # Basic error safety
    if response.status_code != 200:
        return {"error": f"API error: {response.status_code}", "details": response.text}

    reply = response.json()["choices"][0]["message"]["content"]
    return {"reply": reply}
