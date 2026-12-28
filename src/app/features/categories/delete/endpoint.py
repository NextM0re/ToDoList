from fastapi import APIRouter, Depends, Response
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.session import get_session
from app.infrastructure.security.token_provider import AccessTokenClaims
from app.shared.dependencies.auth import get_current_identity

from .handler import handle


router = APIRouter()


@router.delete("/delete", status_code=204, response_class=Response)
async def delete_category(id: int, identity: AccessTokenClaims = Depends(get_current_identity), session: AsyncSession = Depends(get_session)) -> None:
    await handle(
        user_id=identity.user_id,
        category_id=id,
        session=session,
    )
