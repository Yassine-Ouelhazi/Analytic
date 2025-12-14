from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Text, TIMESTAMP, func
from pydantic import BaseModel
from typing import List


Base = declarative_base()


class Event(Base, BaseModel):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, autoincrement=True)
    page = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(
        TIMESTAMP, server_default=func.now(), onupdate=func.now())

    class Config:
        from_attributes = True


class EventCreateSchema(BaseModel):
    page: str


class EventUpdateSchema(BaseModel):
    description: str


class EventListSchema(BaseModel):
    events: List[Event]
    res: List[int]
