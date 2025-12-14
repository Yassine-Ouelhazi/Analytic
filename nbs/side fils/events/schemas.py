from pydantic import BaseModel
from typing import List


class EventSchema(BaseModel):
    id: int
    page: str = ""
    description: str = ""


class EventCreateSchema(BaseModel):
    page: str


class EventUpdateSchema(BaseModel):
    description: str


class EventListSchema(BaseModel):
    events: List[EventSchema]
    res: List[int]
