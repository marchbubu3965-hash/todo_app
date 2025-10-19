from pydantic import BaseModel

class TodoBase(BaseModel):
    title: str
    description: str | None = None

class TodoCreate(TodoBase):
    pass

class TodoResponse(TodoBase):
    id: int
    completed: bool

    class Config:
        from_attributes = True  # ⚠️ Pydantic v2 的新寫法（取代 orm_mode=True）
