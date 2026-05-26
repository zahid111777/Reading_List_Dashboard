from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from services.auth_service import get_current_user
from services.wrapped_service import generate_wrapped_pdf
from services.insight_service import get_wrapped_narrative

router = APIRouter(prefix="/export", tags=["Export"])


@router.get("/wrapped/{year}")
async def export_wrapped_pdf(year: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Generate narrative first
    wrapped_data = await get_wrapped_narrative(db, current_user.id, year)
    narrative = wrapped_data.get("narrative", "")

    pdf_buffer = generate_wrapped_pdf(db, current_user.id, year, narrative)

    return StreamingResponse(
        pdf_buffer,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=reading_wrapped_{year}.pdf"},
    )
