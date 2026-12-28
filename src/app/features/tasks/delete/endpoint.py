from fastapi import APIRouter, Response

from app.shared.dependencies.auth import CurrentIdentity
from app.shared.dependencies.database import SessionDep
from app.shared.validation import IntId

from .handler import handle

router = APIRouter()


@router.delete("/delete", status_code=204, response_class=Response)
async def delete_task(
    id: IntId,
    identity: CurrentIdentity,
    session: SessionDep,
) -> None:
    """Deletes one of your tasks and leaves its category intact."""
    await handle(
        user_id=identity.user_id,
        task_id=id,
        session=session,
    )
