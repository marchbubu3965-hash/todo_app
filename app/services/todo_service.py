from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.todo_model import Todo
from app.schemas.todo_schema import TodoCreate, TodoUpdate

def create_todo(db: Session, todo_in: TodoCreate) -> Todo:
    todo = Todo(title=todo_in.title, description=todo_in.description)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo

def get_todo(db: Session, todo_id: int) -> Optional[Todo]:
    return db.get(Todo, todo_id)

def list_todos(db: Session) -> List[Todo]:
    return db.query(Todo).order_by(Todo.id.desc()).all()

def update_todo(db: Session, todo_id: int, todo_in: TodoUpdate) -> Optional[Todo]:
    todo = db.get(Todo, todo_id)
    if not todo:
        return None
    if todo_in.title is not None:
        todo.title = todo_in.title
    if todo_in.description is not None:
        todo.description = todo_in.description
    if todo_in.completed is not None:
        todo.completed = todo_in.completed
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo

def delete_todo(db: Session, todo_id: int) -> bool:
    todo = db.get(Todo, todo_id)
    if not todo:
        return False
    db.delete(todo)
    db.commit()
    return True

