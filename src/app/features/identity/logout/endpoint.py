from fastapi import APIRouter, Response

from app.shared.dependencies.database import SessionDep

from .handler import handle
from .schemas import LogoutRequest

router = APIRouter()


@router.post("/logout", status_code=204, response_class=Response)
async def logout(data: LogoutRequest, session: SessionDep) -> None:
    """Ends the session linked to the supplied refresh token."""
    await handle(
        refresh_token=data.refresh_token.get_secret_value(),
        session=session,
    )
