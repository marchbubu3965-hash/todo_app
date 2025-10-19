
# app/core/dependencies.py
from fastapi import Header, HTTPException, status
from app.core.settings import settings

def check_sa_permission(x_sa_key: str = Header(None)):
    if x_sa_key != settings.SA_SECRET_KEY:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to perform this action",
        )
