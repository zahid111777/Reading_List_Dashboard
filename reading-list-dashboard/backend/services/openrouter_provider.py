import os
import httpx
from dotenv import load_dotenv

load_dotenv()


async def call_openrouter(prompt: str, api_key: str = None, model: str = None) -> str:
    key = api_key or os.getenv("OPENROUTER_API_KEY")
    mdl = model or os.getenv("OPENROUTER_MODEL", "meta-llama/llama-3-70b-instruct:free")
    if not key:
        raise ValueError("OpenRouter API key not configured")

    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "http://localhost:3000",
                "X-Title": "Reading List Dashboard",
            },
            json={
                "model": mdl,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.7,
                "max_tokens": 2048,
            },
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
