from uuid import UUID

from sqlalchemy import inspect, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.category import Category
from app.domain.entities.task import Task

from .schemas import GetFilteredTasksRequest, GetFilteredTasksResponse, GetTaskResponse


async def handle(user_id: UUID, data: GetFilteredTasksRequest, session: AsyncSession) -> GetFilteredTasksResponse:
    categories = inspect(Category).columns
    tasks = inspect(Task).columns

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
