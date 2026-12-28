from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.session import get_session
from app.infrastructure.security.token_provider import AccessTokenClaims
from app.shared.dependencies.auth import get_current_identity

from .handler import handle
from .schemas import UpdateCategoryRequest, UpdateCategoryResponse


router = APIRouter()


@router.patch("/update", response_model=UpdateCategoryResponse)
async def update_category(id: int, data: UpdateCategoryRequest, identity: AccessTokenClaims = Depends(get_current_identity), session: AsyncSession = Depends(get_session)):
    return await handle(
        user_id=identity.user_id,
        session_id=identity.session_id,
        category_id=id,
        name=data.name,
        session=session,
    )
