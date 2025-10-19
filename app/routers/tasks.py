# app/routers/tasks.py
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import asc, desc
from datetime import datetime, timezone
from typing import List, Optional

from app.core.database import get_db
from app.models.task import Task
from app.schemas.task import (
    TaskCreate,
    TaskRead,
    TaskUpdate,
    TaskBulkUpdate,
    TaskStatus,
)

router = APIRouter(prefix="/tasks", tags=["Tasks"])


# ✅ 查詢任務（可篩選 status、排序 due_date）
@router.get("/", response_model=List[TaskRead])
def list_tasks(
    db: Session = Depends(get_db),
    status: Optional[TaskStatus] = Query(None, description="Filter by status (todo/doing/done)"),
    due_sort: Optional[str] = Query(None, regex="^(asc|desc)$", description="Sort by due_date asc/desc"),
):
    query = db.query(Task)

    if status:
        query = query.filter(Task.status == status)

    if due_sort:
        if due_sort == "asc":
            query = query.order_by(asc(Task.due_date))
        else:
            query = query.order_by(desc(Task.due_date))

    return query.all()


# ✅ 建立任務
@router.post("/", response_model=TaskRead)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    db_task = Task(**task.dict())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


# ✅ 取得單筆任務
@router.get("/{task_id}", response_model=TaskRead)
def get_task(task_id: int, db: Session = Depends(get_db)):
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task


# ✅ 更新單筆任務
@router.put("/{task_id}", response_model=TaskRead)
def update_task(task_id: int, updated_data: TaskUpdate, db: Session = Depends(get_db)):
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    for key, value in updated_data.dict(exclude_unset=True).items():
        setattr(db_task, key, value)

    db.commit()
    db.refresh(db_task)
    return db_task


# ✅ 刪除單筆任務
@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(db_task)
    db.commit()
    return {"detail": "Task deleted successfully"}


# ✅ 批次更新任務狀態
@router.put("/bulk_update", response_model=List[TaskRead])
def bulk_update_tasks(payload: TaskBulkUpdate, db: Session = Depends(get_db)):
    tasks = db.query(Task).filter(Task.id.in_(payload.task_ids)).all()
    if not tasks:
        raise HTTPException(status_code=404, detail="No tasks found for given IDs")

    for t in tasks:
        t.status = payload.status
        t.updated_at = datetime.now(timezone.utc)

    db.commit()
    for t in tasks:
        db.refresh(t)
    return tasks
