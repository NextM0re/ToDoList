from fastapi import FastAPI

from app.infrastructure.database.mappings import user  # noqa: F401

from .features.identity.router import router as identity_router
from .features.users.router import router as users_router


app = FastAPI(title="ToDoList")

app.include_router(identity_router)
app.include_router(users_router)