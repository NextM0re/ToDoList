from fastapi import APIRouter, Depends, Response
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.session import get_session
from app.infrastructure.security.token_provider import AccessTokenClaims
from app.shared.dependencies.auth import get_current_identity

from .handler import handle
from .schemas import ChangePasswordRequest


router = APIRouter()


@router.patch("/password", status_code=204, response_class=Response)
async def change_password(data: ChangePasswordRequest, identity: AccessTokenClaims = Depends(get_current_identity), session: AsyncSession = Depends(get_session)) -> None:
    await handle(
        user_id=identity.user_id,
        session_id=identity.session_id,
        current_password=data.current_password.get_secret_value(),
        new_password=data.new_password.get_secret_value(),
        session=session,
    )
