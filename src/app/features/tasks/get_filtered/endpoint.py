from typing import Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.session import get_session
from app.infrastructure.security.token_provider import AccessTokenClaims
from app.shared.dependencies.auth import get_current_identity

from .handler import handle
from .schemas import GetFilteredTasksRequest, GetFilteredTasksResponse


router = APIRouter()


@router.get("/get_filtered")
async def get_filtered_tasks(data: Annotated[GetFilteredTasksRequest, Query()], identity: AccessTokenClaims = Depends(get_current_identity), session: AsyncSession = Depends(get_session)) -> GetFilteredTasksResponse:
    return await handle(
        user_id=identity.user_id,
        session_id=identity.session_id,
        data=data,
        session=session,
    )
