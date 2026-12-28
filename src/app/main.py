from fastapi import FastAPI

from app.infrastructure.database.mappings import register_mappings
from app.shared.exception_handlers import register_exception_handlers

from .features.categories.router import router as categories_router
from .features.identity.router import router as identity_router
from .features.tasks.router import router as tasks_router
from .features.users.router import router as users_router


register_mappings()

app = FastAPI(title="ToDoList")
register_exception_handlers(app)

app.include_router(identity_router)
app.include_router(users_router)
app.include_router(categories_router)
app.include_router(tasks_router)
