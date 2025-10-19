# app/api/v1.py
from fastapi import APIRouter
from app.api.routers import auth, tasks, contacts  # contacts 檔案同 tasks 類似
api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(contacts.router)
api_router.include_router(tasks.router)

