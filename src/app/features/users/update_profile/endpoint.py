from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.session import get_session
from app.infrastructure.security.token_provider import AccessTokenClaims
from app.shared.dependencies.auth import get_current_identity

from ..get_profile.schemas import GetProfileResponse
from .handler import handle
from .schemas import UpdateProfileRequest


router = APIRouter()


@router.patch("/update_profile", response_model=GetProfileResponse)
async def update_profile(data: UpdateProfileRequest, identity: AccessTokenClaims = Depends(get_current_identity), session: AsyncSession = Depends(get_session)):
    return await handle(
        user_id=identity.user_id,
        session_id=identity.session_id,
        data=data,
        session=session,
    )
