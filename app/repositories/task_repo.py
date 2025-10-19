from sqlalchemy.orm import Session
from typing import List, Optional, Tuple
from app.models.task import Task, TaskStatus

def list_tasks(db: Session, status: Optional[TaskStatus], sort_due: Optional[str], skip:int, limit:int) -> Tuple[List[Task], int]:
    q = db.query(Task)
    if status: q = q.filter(Task.status == status)
    if sort_due == "asc": q = q.order_by(Task.due_date.asc().nulls_last())
    elif sort_due == "desc": q = q.order_by(Task.due_date.desc().nulls_last())
    total = q.count()
    items = q.offset(skip).limit(limit).all()
    return items, total

def create_task(db: Session, data: dict) -> Task:
    obj = Task(**data); db.add(obj); db.commit(); db.refresh(obj); return obj

def get_task(db: Session, id:int) -> Optional[Task]:
    return db.query(Task).get(id)

def update_task(db: Session, id:int, data:dict) -> Optional[Task]:
    obj = get_task(db, id);
    if not obj: return None
    for k,v in data.items(): setattr(obj,k,v)
    db.commit(); db.refresh(obj); return obj

def delete_task(db: Session, id:int) -> bool:
    obj = get_task(db,id);
    if not obj: return False
    db.delete(obj); db.commit(); return True

