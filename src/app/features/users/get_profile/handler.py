from uuid import UUID

from sqlalchemy import inspect, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.user import User

from .schemas import GetProfileResponse


async def handle(user_id: UUID, session: AsyncSession) -> GetProfileResponse:
    """Loads only the fields shown in the profile."""
    users = inspect(User).columns

    query = select(
        users.id, users.email, users.first_name, users.last_name
    ).where(users.id == user_id)
    profile = (await session.execute(query)).mappings().one()

    return GetProfileResponse.model_validate(profile)
