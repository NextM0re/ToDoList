from fastapi import APIRouter

from app.shared.dependencies.auth import CurrentIdentity
from app.shared.dependencies.database import SessionDep

from .handler import handle
from .schemas import GetProfileResponse

router = APIRouter()


@router.get("/get_profile")
async def get_profile(
    identity: CurrentIdentity, session: SessionDep
) -> GetProfileResponse:
    """Returns your ID, email, first name and last name."""
    return await handle(
        user_id=identity.user_id,
        session=session,
    )
