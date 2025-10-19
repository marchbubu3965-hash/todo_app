# app/schemas/task.py
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from enum import Enum


class TaskStatus(str, Enum):
    todo = "todo"
    doing = "doing"
    done = "done"


class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: Optional[TaskStatus] = TaskStatus.todo
    priority: Optional[int] = 3
    due_date: Optional[datetime] = None
    contact_id: Optional[int] = None


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None
    priority: Optional[int] = None
    due_date: Optional[datetime] = None
    contact_id: Optional[int] = None


class TaskBulkUpdate(BaseModel):
    task_ids: List[int]
    status: TaskStatus


class TaskRead(TaskBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
