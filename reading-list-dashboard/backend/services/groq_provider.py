import os
import httpx
from dotenv import load_dotenv

load_dotenv()


async def call_groq(prompt: str, api_key: str = None, model: str = None) -> str:
    key = api_key or os.getenv("GROQ_API_KEY")
    mdl = model or os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    if not key:
        raise ValueError("Groq API key not configured")

    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(
            "https://api.groq.com/openai/v1/chat/completions",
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
