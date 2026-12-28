from fastapi import APIRouter, Response

from app.shared.dependencies.auth import CurrentIdentity
from app.shared.dependencies.database import SessionDep

from .handler import handle

router = APIRouter()


@router.delete("/account", status_code=204, response_class=Response)
async def delete_account(
    identity: CurrentIdentity, session: SessionDep
) -> None:
    """Disables the account and ends all sessions.

    The email stays reserved after deletion.
    """
    await handle(
        user_id=identity.user_id,
        session=session,
    )
