from fastapi import APIRouter, Depends, Response
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.session import get_session

from .handler import handle
from .schemas import LogoutRequest


router = APIRouter()


@router.post("/logout", status_code=204, response_class=Response)
async def logout(data: LogoutRequest, session: AsyncSession = Depends(get_session)) -> None:
    await handle(
        data.refresh_token.get_secret_value(),
        session
    )
