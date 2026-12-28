from fastapi import APIRouter

from app.shared.dependencies.database import SessionDep

from .handler import handle
from .schemas import RefreshRequest, RefreshResponse


router = APIRouter()


@router.post("/refresh")
async def refresh(data: RefreshRequest, session: SessionDep) -> RefreshResponse:
    return await handle(
        refresh_token=data.refresh_token.get_secret_value(),
        session=session,
    )
