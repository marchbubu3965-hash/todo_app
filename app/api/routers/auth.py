
from fastapi import APIRouter
from app.core.config import settings
from app.schemas.auth import TokenOut

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=TokenOut)
def login():
    # demo：直接回傳固定 token，作業加分：改 JWT
    return {"access_token": settings.jwt_secret, "token_type": "bearer"}
