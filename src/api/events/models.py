from sqlmodel import SQLModel, Field
from typing import List, Optional
from datetime import datetime


class Event(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    page: str = Field(max_length=255)
    description: Optional[str] = None
    focus: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class EventCreateSchema(SQLModel):
    page: str


class EventUpdateSchema(SQLModel):
    description: str


class EventListSchema(SQLModel):
    events: List[Event]
    res: List[int]
