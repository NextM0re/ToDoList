from fastapi import APIRouter

from app.shared.dependencies.database import SessionDep

from ..auth_session_service import TokenPair
from .handler import handle
from .schemas import RegisterRequest

router = APIRouter()


@router.post("/register", status_code=201)
async def register(data: RegisterRequest, session: SessionDep) -> TokenPair:
    """Creates an account and signs the new user in immediately."""
    return await handle(
        email=data.email,
        password=data.password.get_secret_value(),
        session=session,
    )
