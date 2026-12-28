from fastapi import APIRouter

from app.shared.dependencies.auth import CurrentIdentity
from app.shared.dependencies.database import SessionDep

from .handler import handle
from .schemas import CreateTaskRequest, CreateTaskResponse

router = APIRouter()


@router.post("/create", status_code=201, response_model=CreateTaskResponse)
async def create_task(
    data: CreateTaskRequest, identity: CurrentIdentity, session: SessionDep
):
    """Uses your default category if you omit `category_id`."""
    return await handle(
        user_id=identity.user_id,
        name=data.name,
        description=data.description,
        category_id=data.category_id,
        session=session,
    )
