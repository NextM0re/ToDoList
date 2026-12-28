from fastapi import APIRouter

from app.shared.dependencies.auth import CurrentIdentity
from app.shared.dependencies.database import SessionDep
from app.shared.validation import IntId

from .handler import handle
from .schemas import UpdateTaskRequest, UpdateTaskResponse

router = APIRouter()


@router.patch("/update", response_model=UpdateTaskResponse)
async def update_task(
    id: IntId,
    data: UpdateTaskRequest,
    identity: CurrentIdentity,
    session: SessionDep,
):
    """Updates the fields you send. A null `description` clears it."""
    return await handle(
        user_id=identity.user_id,
        task_id=id,
        data=data,
        session=session,
    )
