import os
import httpx
from dotenv import load_dotenv

load_dotenv()


async def call_gemini(prompt: str, api_key: str = None, model: str = None) -> str:
    key = api_key or os.getenv("GEMINI_API_KEY")
    mdl = model or os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
    if not key:
        raise ValueError("Gemini API key not configured")

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{mdl}:generateContent?key={key}"
    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(
            url,
            json={
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {"temperature": 0.7, "maxOutputTokens": 2048},
            },
        )
        response.raise_for_status()
        data = response.json()
        return data["candidates"][0]["content"]["parts"][0]["text"]
