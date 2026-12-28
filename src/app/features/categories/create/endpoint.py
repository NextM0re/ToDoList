from fastapi import APIRouter

from app.shared.dependencies.auth import CurrentIdentity
from app.shared.dependencies.database import SessionDep

from .handler import handle
from .schemas import CreateCategoryRequest, CreateCategoryResponse

router = APIRouter()


@router.post("/create", status_code=201, response_model=CreateCategoryResponse)
async def create_category(
    data: CreateCategoryRequest, identity: CurrentIdentity, session: SessionDep
):
    """Creates a category. Names are unique per user, ignoring case."""
    return await handle(
        user_id=identity.user_id,
        name=data.name,
        session=session,
    )
