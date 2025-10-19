# app/routers/health.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db

router = APIRouter(tags=["Health Check"])

@router.get("/healthz")
def health_check(db: Session = Depends(get_db)):
    try:
        # 嘗試執行一個簡單查詢以測試資料庫連線
        db.execute("SELECT 1")
        db_status = "up"
    except Exception:
        db_status = "down"
    return {"ok": True, "db": db_status}

