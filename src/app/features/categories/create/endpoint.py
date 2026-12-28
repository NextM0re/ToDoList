from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.session import get_session
from app.infrastructure.security.token_provider import AccessTokenClaims
from app.shared.dependencies.auth import get_current_identity

from .handler import handle
from .schemas import CreateCategoryRequest, CreateCategoryResponse


router = APIRouter()


@router.post("/create", status_code=201, response_model=CreateCategoryResponse)
async def create_category(data: CreateCategoryRequest, identity: AccessTokenClaims = Depends(get_current_identity),session: AsyncSession = Depends(get_session)):
    return await handle(
        user_id=identity.user_id,
        session_id=identity.session_id,
        name=data.name,
        session=session,
    )
