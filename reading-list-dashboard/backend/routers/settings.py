from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from schemas.llm import ProviderStatusResponse, ProviderUpdateRequest, ProviderTestRequest
from services.auth_service import get_current_user
from services.llm_service import get_available_providers, get_active_provider, test_provider
from services.encryption_service import encrypt_value

router = APIRouter(prefix="/settings", tags=["Settings"])

PROVIDER_KEY_FIELDS = {
    "groq": "encrypted_groq_key",
    "openrouter": "encrypted_openrouter_key",
    "openai": "encrypted_openai_key",
    "gemini": "encrypted_gemini_key",
}


@router.get("/providers", response_model=ProviderStatusResponse)
def get_providers(current_user: User = Depends(get_current_user)):
    available = get_available_providers()
    return ProviderStatusResponse(
        groq=available.get("groq", False),
        openrouter=available.get("openrouter", False),
        openai=available.get("openai", False),
        gemini=available.get("gemini", False),
        active_provider=get_active_provider(),
    )


@router.put("/providers")
def update_provider(
    req: ProviderUpdateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    field = PROVIDER_KEY_FIELDS.get(req.provider)
    if not field:
        return {"error": "Invalid provider"}

    encrypted = encrypt_value(req.api_key)
    setattr(current_user, field, encrypted)
    current_user.preferred_provider = req.provider
    db.commit()
    return {"status": "updated", "provider": req.provider}


@router.post("/providers/test")
async def test_provider_endpoint(
    req: ProviderTestRequest,
    current_user: User = Depends(get_current_user),
):
    provider = req.provider or get_active_provider()
    if not provider:
        return {"success": False, "message": "No provider available"}

    success = await test_provider(provider)
    return {"success": success, "provider": provider}
