import os, requests

KEY = os.getenv("GEMINI_API_KEY")
MODEL = "models/gemini-2.0-flash"

def generate(text: str) -> str:
    if not KEY:
        return "Gemini API key not set"

    url = f"https://generativelanguage.googleapis.com/v1beta/{MODEL}:generateContent?key={KEY}"
    r = requests.post(url, json={
        "contents": [{"role":"user","parts":[{"text":text}]}]
    })
    if r.status_code != 200:
        return "Gemini error"

    return r.json()["candidates"][0]["content"]["parts"][0]["text"]
