from fastapi import APIRouter

from app.shared.dependencies.auth import CurrentIdentity
from app.shared.dependencies.database import SessionDep

from .handler import handle
from .schemas import UpdateProfileRequest, UpdateProfileResponse

router = APIRouter()


@router.patch("/update_profile", response_model=UpdateProfileResponse)
async def update_profile(
    data: UpdateProfileRequest, identity: CurrentIdentity, session: SessionDep
):
    """Updates your profile. Use null to clear either name."""
    return await handle(
        user_id=identity.user_id,
        data=data,
        session=session,
    )
