from fastapi import APIRouter, Depends
from app.core.security import verify_token

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

@router.get("/protected")
def protected_route(_ = Depends(verify_token)):
    return {"msg": "Token is valid, access granted!"}

