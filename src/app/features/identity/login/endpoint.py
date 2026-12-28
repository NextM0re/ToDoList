from fastapi import APIRouter

from app.shared.dependencies.database import SessionDep

from ..auth_session_service import TokenPair
from .handler import handle
from .schemas import LoginRequest

router = APIRouter()


@router.post("/login")
async def login(data: LoginRequest, session: SessionDep) -> TokenPair:
    """Exchanges an email and password for access and refresh tokens."""
    return await handle(
        email=data.email,
        password=data.password.get_secret_value(),
        session=session,
    )
