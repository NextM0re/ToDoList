from fastapi import APIRouter

from .hello.endpoint import router as hello_router

router = APIRouter(prefix="/identity", tags=["Identity"])
router.include_router(hello_router)
