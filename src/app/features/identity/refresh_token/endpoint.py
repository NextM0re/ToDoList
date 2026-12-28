from fastapi import APIRouter, Depends, Response
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.session import get_session

from .handler import handle
from .schemas import RefreshRequest, RefreshResponse


router = APIRouter()


@router.post("/refresh")
async def refresh(data: RefreshRequest, session: AsyncSession = Depends(get_session))-> RefreshResponse:
    return await handle(
        data.refresh_token.get_secret_value(),
        session,
    )