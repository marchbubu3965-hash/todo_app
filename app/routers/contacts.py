
# app/routers/contact_router.py

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.contact import Contact
from app.schemas.contact import ContactCreate, ContactResponse
from app.core.dependencies import check_sa_permission  # 可選，刪除時使用
from sqlalchemy import func
from datetime import datetime, timezone
from app.models.task import Task
from app.schemas.task import TaskRead, TaskStatus

router = APIRouter(prefix="/contacts", tags=["Contacts"])

@router.post("/", response_model=ContactResponse)
def create_contact(contact: ContactCreate, db: Session = Depends(get_db)):
    try:
        new_contact = Contact(**contact.model_dump())
        db.add(new_contact)
        db.commit()
        db.refresh(new_contact)
        return new_contact
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.get("/", response_model=List[ContactResponse])
def list_contacts(db: Session = Depends(get_db)):
    return db.query(Contact).all()

@router.get("/{contact_id}", response_model=ContactResponse)
def get_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = db.query(Contact).filter(Contact.id == contact_id).first()
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    return contact

@router.put("/{contact_id}", response_model=ContactResponse)
def update_contact(contact_id: int, update_data: ContactCreate, db: Session = Depends(get_db)):
    contact = db.query(Contact).filter(Contact.id == contact_id).first()
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")

    for key, value in update_data.dict().items():
        setattr(contact, key, value)

    db.commit()
    db.refresh(contact)
    return contact

@router.delete("/{contact_id}", dependencies=[Depends(check_sa_permission)])
def delete_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = db.query(Contact).filter(Contact.id == contact_id).first()
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")

    db.delete(contact)
    db.commit()
    return {"message": "Contact deleted successfully"}

# ✅ 查詢該聯絡人的所有任務
@router.get("/{contact_id}/tasks", response_model=list[TaskRead])
def get_contact_tasks(contact_id: int, db: Session = Depends(get_db)):
    contact = db.query(Contact).filter(Contact.id == contact_id).first()
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")

    return db.query(Task).filter(Task.contact_id == contact_id).all()


# ✅ 查詢該聯絡人的任務統計
@router.get("/{contact_id}/tasks/stats")
def get_contact_task_stats(contact_id: int, db: Session = Depends(get_db)):
    contact = db.query(Contact).filter(Contact.id == contact_id).first()
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")

    total = db.query(func.count(Task.id)).filter(Task.contact_id == contact_id).scalar()
    todo = db.query(func.count(Task.id)).filter(Task.contact_id == contact_id, Task.status == TaskStatus.todo).scalar()
    doing = db.query(func.count(Task.id)).filter(Task.contact_id == contact_id, Task.status == TaskStatus.doing).scalar()
    done = db.query(func.count(Task.id)).filter(Task.contact_id == contact_id, Task.status == TaskStatus.done).scalar()
    overdue = db.query(func.count(Task.id)).filter(
        Task.contact_id == contact_id,
        Task.status != TaskStatus.done,
        Task.due_date < datetime.now(timezone.utc)
    ).scalar()

    return {
        "total": total,
        "todo": todo,
        "doing": doing,
        "done": done,
        "overdue": overdue,
    }
