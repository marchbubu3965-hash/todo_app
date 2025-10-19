# app/schemas/todo.py

from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None

class TodoCreate(TodoBase):
    is_done: bool = False  # 新增時是否完成，預設 False

class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_done: Optional[bool] = None

class TodoResponse(TodoBase):
    id: int
    is_done: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
