from fastapi import APIRouter

from .login.endpoint import router as login_router
from .logout.endpoint import router as logout_router
from .refresh_token.endpoint import router as refresh_router
from .register.endpoint import router as register_router


router = APIRouter(prefix="/identity", tags=["Identity"])

router.include_router(register_router)
router.include_router(login_router)
router.include_router(refresh_router)
router.include_router(logout_router)
