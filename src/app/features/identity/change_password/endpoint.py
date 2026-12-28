from fastapi import APIRouter, Response

from app.shared.dependencies.auth import CurrentIdentity
from app.shared.dependencies.database import SessionDep

from .handler import handle
from .schemas import ChangePasswordRequest

router = APIRouter()


@router.patch("/password", status_code=204, response_class=Response)
async def change_password(
    data: ChangePasswordRequest, identity: CurrentIdentity, session: SessionDep
) -> None:
    """Changes the password and signs out all other sessions."""
    await handle(
        user_id=identity.user_id,
        session_id=identity.session_id,
        current_password=data.current_password.get_secret_value(),
        new_password=data.new_password.get_secret_value(),
        session=session,
    )
