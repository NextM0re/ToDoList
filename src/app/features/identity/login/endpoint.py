from fastapi import APIRouter, Depends, Response
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.session import get_session

from .handler import handle
from .schemas import LoginRequest, LoginResponse


router = APIRouter()


@router.post("/login")
async def login(data: LoginRequest, session: AsyncSession = Depends(get_session),) -> LoginResponse:
    return await handle(
        data.email,
        data.password.get_secret_value(),
        session,
    )