from fastapi import APIRouter

from .create.endpoint import router as create_router
from .get_all.endpoint import router as get_all_router
from .update.endpoint import router as update_router
from .delete.endpoint import router as delete_router


router = APIRouter(prefix="/categories", tags=["Categories"])

router.include_router(create_router)
router.include_router(get_all_router)
router.include_router(update_router)
router.include_router(delete_router)
