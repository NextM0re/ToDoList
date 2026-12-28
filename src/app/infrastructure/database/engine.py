from sqlalchemy.ext.asyncio import create_async_engine

from app.infrastructure.config import database_url

engine = create_async_engine(
    database_url,
    pool_pre_ping=True,
)
