from fastapi import APIRouter, Depends, Query
from models.user import User
from services.auth_service import get_current_user
from services.open_library_service import search_books

router = APIRouter(prefix="/search", tags=["Book Search"])


@router.get("/books")
async def search_open_library(q: str = Query(..., min_length=1), current_user: User = Depends(get_current_user)):
    results = await search_books(q)
    return {"query": q, "results": results, "count": len(results)}
