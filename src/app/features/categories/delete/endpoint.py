from fastapi import APIRouter, Response

from app.shared.dependencies.auth import CurrentIdentity
from app.shared.dependencies.database import SessionDep

from .handler import handle


router = APIRouter()


@router.delete("/delete", status_code=204, response_class=Response)
async def delete_category(id: int, identity: CurrentIdentity, session: SessionDep) -> None:
    await handle(
        user_id=identity.user_id,
        category_id=id,
        session=session,
    )
