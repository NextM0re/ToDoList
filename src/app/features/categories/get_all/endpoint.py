from fastapi import APIRouter

from app.shared.dependencies.auth import CurrentIdentity
from app.shared.dependencies.database import SessionDep

from .handler import handle
from .schemas import GetCategoryResponse

router = APIRouter()


@router.get("/get_all")
async def get_all_categories(
    identity: CurrentIdentity, session: SessionDep
) -> list[GetCategoryResponse]:
    """Lists your categories with the default category first."""
    return await handle(
        user_id=identity.user_id,
        session=session,
    )
