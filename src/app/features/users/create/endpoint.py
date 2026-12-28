from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.routing import APIRoute
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.session import get_session

from .handler import handle
from .schemas import CreateUserRequest, CreateUserResponse


router = APIRouter()

@router.post("", status_code=201, response_model=CreateUserResponse)
async def create_user(data: CreateUserRequest, session: AsyncSession = Depends(get_session)):
    return await handle(
        data.email,
        data.password.get_secret_value(),
        session,
    )