from fastapi import Depends, HTTPException, status
from app.core.database import SessionLocal
from app.core.config import settings

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

def get_current_user(token: str | None = None):
    # 簡易示意：實務請用 JWT 驗簽
    if token != settings.jwt_secret:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    return {"sub": "demo-user"}

