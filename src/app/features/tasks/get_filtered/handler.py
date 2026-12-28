from uuid import UUID

from sqlalchemy import func, inspect, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.category import Category
from app.domain.entities.task import Task
from app.domain.entities.user import User
from app.domain.exceptions.base import InvalidAccessTokenError

from .schemas import GetFilteredTasksRequest, GetFilteredTasksResponse, GetTaskResponse


async def handle(user_id: UUID, session_id: UUID, data: GetFilteredTasksRequest, session: AsyncSession) -> GetFilteredTasksResponse:
    users = inspect(User).columns
    sessions = inspect(AuthSession).columns
    categories = inspect(Category).columns
    tasks = inspect(Task).columns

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
    )
    if await session.scalar(session_query) is None:
        raise InvalidAccessTokenError()

    query = (
        select(tasks.id, tasks.name, tasks.description, tasks.category_id, tasks.status)
        .join(Category)
        .where(categories.user_id == user_id)
    )

    if data.category_ids is not None:
        query = query.where(tasks.category_id.in_(data.category_ids))
    if data.statuses is not None:
        query = query.where(tasks.status.in_(data.statuses))
    if data.cursor is not None:
        query = query.where(tasks.id < data.cursor)

    query = query.order_by(tasks.id.desc()).limit(data.limit + 1)
    rows = (await session.execute(query)).mappings().all()
    items = [GetTaskResponse.model_validate(row) for row in rows[:data.limit]]

    return GetFilteredTasksResponse(
        items=items,
        next_cursor=items[-1].id if len(rows) > data.limit else None,
    )
