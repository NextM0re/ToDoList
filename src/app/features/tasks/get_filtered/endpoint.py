from typing import Annotated

from fastapi import APIRouter, Query

from app.shared.dependencies.auth import CurrentIdentity
from app.shared.dependencies.database import SessionDep

from .handler import handle
from .schemas import GetFilteredTasksRequest, GetFilteredTasksResponse

router = APIRouter()


@router.get("/get_filtered")
async def get_filtered_tasks(
    data: Annotated[GetFilteredTasksRequest, Query()],
    identity: CurrentIdentity,
    session: SessionDep,
) -> GetFilteredTasksResponse:
    """Lists tasks newest first. Filter by category, status, or both.

    For the next page, keep the same filters and pass `next_cursor`
    as `cursor`. A null `next_cursor` marks the last page.
    """
    return await handle(
        user_id=identity.user_id,
        data=data,
        session=session,
    )
