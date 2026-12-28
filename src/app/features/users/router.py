from fastapi import APIRouter

from .create.endpoint import router as create_router


router = APIRouter(tags=["Users"])

router.include_router(create_router, prefix="/users")