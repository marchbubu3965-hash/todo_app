from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.models.todo_model import Todo
from app.schemas.todo import TodoResponse
from app.db.database import get_db

router = APIRouter()

@router.post("/todos/", response_model=schemas.Todo)
def create_todo(todo: schemas.TodoCreate, db: Session = Depends(database.get_db)):
    db_todo = models.Todo(**todo.dict())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo
    
@router.get("/", response_model=List[TodoResponse])
def get_todos(db: Session = Depends(get_db)):
    return db.query(Todo).all()
