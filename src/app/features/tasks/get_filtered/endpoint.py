from typing import Annotated

from fastapi import APIRouter, Query

from app.shared.dependencies.auth import CurrentIdentity
from app.shared.dependencies.database import SessionDep

from .handler import handle
from .schemas import GetFilteredTasksRequest, GetFilteredTasksResponse


router = APIRouter()


@router.get("/get_filtered")
async def get_filtered_tasks(data: Annotated[GetFilteredTasksRequest, Query()], identity: CurrentIdentity, session: SessionDep) -> GetFilteredTasksResponse:
    return await handle(
        user_id=identity.user_id,
        data=data,
        session=session,
    )
