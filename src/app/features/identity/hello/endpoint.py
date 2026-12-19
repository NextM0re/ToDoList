from fastapi import APIRouter

from .handler import handle

router = APIRouter()


@router.get("/hello/{name}")
async def say_hello(name: str):
    return handle(name)
