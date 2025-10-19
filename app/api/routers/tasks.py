from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.schemas.task import TaskCreate, TaskUpdate, TaskRead
from app.services import task_service
from app.api.deps import get_db, get_current_user

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.get("", response_model=List[TaskRead])
def list_tasks(
    status: Optional[str] = Query(None),
    due_sort: Optional[str] = Query(None, pattern="^(asc|desc)$"),
    page: int = 1, size: int = 20,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    items, total = task_service.list_tasks(db, status, due_sort, page, size)
    # 可加上 Content-Range, X-Total-Count header（略）
    return items

@router.post("", response_model=TaskRead, status_code=201)
def create_task(payload: TaskCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return task_service.create_task(db, payload.dict())

@router.get("/{id}", response_model=TaskRead)
def get_task(id:int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    from app.repositories.task_repo import get_task
    obj = get_task(db, id);
    if not obj: from fastapi import HTTPException; raise HTTPException(404, "Task not found")
    return obj

@router.put("/{id}", response_model=TaskRead)
def update_task(id:int, payload: TaskUpdate, db: Session=Depends(get_db), user=Depends(get_current_user)):
    from app.repositories.task_repo import update_task
    obj = update_task(db, id, payload.dict());
    if not obj: from fastapi import HTTPException; raise HTTPException(404, "Task not found")
    return obj

@router.delete("/{id}", status_code=204)
def delete_task(id:int, db: Session=Depends(get_db), user=Depends(get_current_user)):
    from app.repositories.task_repo import delete_task
    ok = delete_task(db, id)
    if not ok: from fastapi import HTTPException; raise HTTPException(404, "Task not found")

