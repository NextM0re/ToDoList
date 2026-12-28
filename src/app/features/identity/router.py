from fastapi import APIRouter

from .change_password.endpoint import router as change_password_router
from .delete_account.endpoint import router as delete_account_router
from .login.endpoint import router as login_router
from .logout.endpoint import router as logout_router
from .refresh_token.endpoint import router as refresh_router
from .register.endpoint import router as register_router


router = APIRouter(prefix="/identity", tags=["Identity"])

router.include_router(register_router)
router.include_router(login_router)
router.include_router(refresh_router)
router.include_router(logout_router)
router.include_router(change_password_router)
router.include_router(delete_account_router)
