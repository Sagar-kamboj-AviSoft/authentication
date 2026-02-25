from fastapi import APIRouter

connect_router = APIRouter()

from core.v1.user_login import ( router as user_login_router_v1)

connect_router.include_router(user_login_router_v1)