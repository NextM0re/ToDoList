from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.session import get_session

from ..auth_session_service import TokenPair
from .handler import handle
from .schemas import RegisterRequest


router = APIRouter()


@router.post("/register", status_code=201)
async def register(data: RegisterRequest, session: AsyncSession = Depends(get_session)) -> TokenPair:
    return await handle(
        data.email,
        data.password.get_secret_value(),
        session,
    )
