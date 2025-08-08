from fastapi import APIRouter
from .agents_controller import router as agents_router

router = APIRouter()
router.include_router(agents_router)
