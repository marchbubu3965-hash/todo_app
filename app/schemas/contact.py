# app/schemas/contact.py

from pydantic import BaseModel, EmailStr
from datetime import datetime

class ContactBase(BaseModel):
    name: str
    email: EmailStr | None = None
    phone: str | None = None
    note: str | None = None

class ContactCreate(ContactBase):
    pass

class ContactResponse(ContactBase):
    id: int
    created_at: datetime | None = None
    updated_at: datetime | None = None

    class Config:
        from_attributes = True

