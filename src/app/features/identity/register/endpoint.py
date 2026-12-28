from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.session import get_session

from .handler import handle
from .schemas import RegisterRequest, RegisterResponse


router = APIRouter()


@router.post("/register", status_code=201, response_model=RegisterResponse)
async def register(
    data: RegisterRequest,
    session: AsyncSession = Depends(get_session),
):
    return await handle(
        data.email,
        data.password.get_secret_value(),
        session,
    )
