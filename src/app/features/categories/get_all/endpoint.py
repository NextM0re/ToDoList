from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.session import get_session
from app.infrastructure.security.token_provider import AccessTokenClaims
from app.shared.dependencies.auth import get_current_identity

from .handler import handle
from .schemas import GetCategoryResponse


router = APIRouter()


@router.get("/get_all")
async def get_all_categories(identity: AccessTokenClaims = Depends(get_current_identity), session: AsyncSession = Depends(get_session)) -> list[GetCategoryResponse]:
    return await handle(
        user_id=identity.user_id,
        session_id=identity.session_id,
        session=session,
    )
