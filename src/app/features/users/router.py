from fastapi import APIRouter

from .get_profile.endpoint import router as get_profile_router
from .update_profile.endpoint import router as update_profile_router


router = APIRouter(prefix="/users", tags=["Users"])

router.include_router(get_profile_router)
router.include_router(update_profile_router)
