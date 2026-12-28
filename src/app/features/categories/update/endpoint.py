from fastapi import APIRouter

from app.shared.dependencies.auth import CurrentIdentity
from app.shared.dependencies.database import SessionDep
from app.shared.validation import IntId

from .handler import handle
from .schemas import UpdateCategoryRequest, UpdateCategoryResponse

router = APIRouter()


@router.patch("/update", response_model=UpdateCategoryResponse)
async def update_category(
    id: IntId,
    data: UpdateCategoryRequest,
    identity: CurrentIdentity,
    session: SessionDep,
):
    """Renames a category unless it's the default one."""
    return await handle(
        user_id=identity.user_id,
        category_id=id,
        name=data.name,
        session=session,
    )
