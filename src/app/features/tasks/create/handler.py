from uuid import UUID

from sqlalchemy import func, inspect, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.category import Category
from app.domain.entities.task import Task
from app.domain.entities.user import User
from app.domain.exceptions.base import InvalidAccessTokenError, NotFoundError


async def handle(user_id: UUID, session_id: UUID, name: str, description: str | None, category_id: int | None, session: AsyncSession) -> Task:
    users = inspect(User).columns
    sessions = inspect(AuthSession).columns
    categories = inspect(Category).columns

    session_query = (
        select(users.id)
        .select_from(User)
        .join(AuthSession)
        .where(
            users.id == user_id,
            users.is_active.is_(True),
            sessions.id == session_id,
            sessions.revoked_at.is_(None),
            sessions.expires_at > func.now(),
        )
        .with_for_update(read=True)
    )

    category_query = (
        select(categories.id)
        .where(
            categories.user_id == user_id,
            categories.is_default.is_(True) if category_id is None else categories.id == category_id,
        )
        .with_for_update(read=True)
    )

    async with session.begin():
        if await session.scalar(session_query) is None:
            raise InvalidAccessTokenError()

        selected_category_id = await session.scalar(category_query)
        if selected_category_id is None:
            raise NotFoundError()

        task = Task(name=name, description=description, category_id=selected_category_id)
        session.add(task)

    return task
