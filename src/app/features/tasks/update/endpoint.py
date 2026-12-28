from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.session import get_session
from app.infrastructure.security.token_provider import AccessTokenClaims
from app.shared.dependencies.auth import get_current_identity

from ..get_filtered.schemas import GetTaskResponse
from .handler import handle
from .schemas import UpdateTaskRequest


router = APIRouter()


@router.patch("/update", response_model=GetTaskResponse)
async def update_task(id: int, data: UpdateTaskRequest, identity: AccessTokenClaims = Depends(get_current_identity), session: AsyncSession = Depends(get_session)):
    return await handle(
        user_id=identity.user_id,
        task_id=id,
        data=data,
        session=session,
    )
