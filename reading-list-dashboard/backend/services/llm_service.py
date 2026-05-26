import os
import asyncio
from dotenv import load_dotenv
from services.groq_provider import call_groq
from services.openrouter_provider import call_openrouter
from services.openai_provider import call_openai
from services.gemini_provider import call_gemini

load_dotenv()

PROVIDER_CHAIN = ["groq", "openrouter", "gemini", "openai"]

PROVIDER_MAP = {
    "groq": call_groq,
    "openrouter": call_openrouter,
    "openai": call_openai,
    "gemini": call_gemini,
}

KEY_ENV_MAP = {
    "groq": "GROQ_API_KEY",
    "openrouter": "OPENROUTER_API_KEY",
    "openai": "OPENAI_API_KEY",
    "gemini": "GEMINI_API_KEY",
}


def get_available_providers() -> dict:
    return {
        provider: bool(os.getenv(KEY_ENV_MAP[provider]))
        for provider in PROVIDER_CHAIN
    }


def get_active_provider() -> str | None:
    for provider in PROVIDER_CHAIN:
        if os.getenv(KEY_ENV_MAP[provider]):
            return provider
    return None


async def call_llm(prompt: str, preferred_provider: str = None) -> str:
    chain = PROVIDER_CHAIN.copy()
    if preferred_provider and preferred_provider in chain:
        chain.remove(preferred_provider)
        chain.insert(0, preferred_provider)

    last_error = None
    for provider in chain:
        env_key = KEY_ENV_MAP.get(provider)
        if not env_key or not os.getenv(env_key):
            continue

        call_fn = PROVIDER_MAP[provider]
        for attempt in range(2):  # retry once on 429
            try:
                result = await call_fn(prompt)
                return result
            except Exception as e:
                last_error = e
                error_str = str(e)
                if "429" in error_str and attempt == 0:
                    await asyncio.sleep(2)
                    continue
                break

    raise ValueError(f"All LLM providers failed. Last error: {last_error}")


async def test_provider(provider: str, api_key: str = None) -> bool:
    if provider not in PROVIDER_MAP:
        return False
    call_fn = PROVIDER_MAP[provider]
    try:
        result = await call_fn("Say 'OK' in one word.", api_key=api_key)
        return bool(result)
    except Exception:
        return False
