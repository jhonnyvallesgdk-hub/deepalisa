from fastapi import FastAPI, Request
import requests

app = FastAPI()

# ❗ ВСТАВЬ СВОЙ КЛЮЧ СЮДА
DEEPSEEK_API_KEY = "sk-d7de104c141948b9a25a1dfcd5fcae29"

@app.post("/")
async def alice(request: Request):
    data = await request.json()

    user_text = data.get("request", {}).get("command", "")

    if not user_text:
        answer = "Задай мне любой вопрос."
    else:
        response = requests.post(
            "https://api.deepseek.com/chat/completions",
            headers={
                "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "deepseek-chat",
                "messages": [
                    {"role": "user", "content": user_text}
                ],
                "max_tokens": 200
            },
            timeout=20
        )

        answer = response.json()["choices"][0]["message"]["content"]

    return {
        "response": {
            "text": answer,
            "end_session": False
        }
    }
