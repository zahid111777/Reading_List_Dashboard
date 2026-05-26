import os
import httpx
from dotenv import load_dotenv

load_dotenv()


async def call_openai(prompt: str, api_key: str = None, model: str = None) -> str:
    key = api_key or os.getenv("OPENAI_API_KEY")
    mdl = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    if not key:
        raise ValueError("OpenAI API key not configured")

    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(
            "https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
            json={
                "model": mdl,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.7,
                "max_tokens": 2048,
            },
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
