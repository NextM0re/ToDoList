from fastapi import APIRouter

from .create.endpoint import router as create_router
from .get_filtered.endpoint import router as get_filtered_router
from .update.endpoint import router as update_router
from .delete.endpoint import router as delete_router


router = APIRouter(prefix="/tasks", tags=["Tasks"])

router.include_router(create_router)
router.include_router(get_filtered_router)
router.include_router(update_router)
router.include_router(delete_router)
