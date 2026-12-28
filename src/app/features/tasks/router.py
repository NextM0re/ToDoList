from fastapi import APIRouter

from .create.endpoint import router as create_router


router = APIRouter(prefix="/tasks", tags=["Tasks"])

router.include_router(create_router)
