from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from .events_models import (
    Event as eventModel,
    EventListSchema,
    EventCreateSchema,
    EventUpdateSchema
)

from api.db.db_session import SessionLocal
from api.events.alternatives.events_models import Event

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# list view
# HTTP Get 'api/events/' endpoints
@router.get("/", response_model=EventListSchema)
def read_events(db: Session = Depends(get_db)) -> EventListSchema:
    items = db.query(Event).all()
    return {
        "items": [{"id": e.id, "page": e.page, "description": e.description} for e in items],
        "res": [len(items)]
    }


@router.get("/{event_id}", response_model=eventModel)
def read_event(event_id: int, db: Session = Depends(get_db)) -> eventModel:
    e = db.get(Event, event_id)
    if not e:
        raise HTTPException(status_code=404, detail="Event not found")
    return {"id": e.id, "page": e.page, "description": e.description}


# Create view
# HTTP Post 'api/events/' endpoints
@router.post("/", response_model=eventModel)
def create_event(payload: EventCreateSchema, db: Session = Depends(get_db)) -> eventModel:
    e = Event(page=payload.page, description=getattr(
        payload, 'description', None))
    db.add(e)
    db.commit()
    db.refresh(e)
    return {"id": e.id, "page": e.page, "description": e.description}


# update view
# HTTP Put 'api/events/{id}' endpoints
@router.put("/{event_id}", response_model=eventModel)
def update_event(event_id: int, payload: EventUpdateSchema, db: Session = Depends(get_db)) -> eventModel:
    e = db.get(Event, event_id)
    if not e:
        raise HTTPException(status_code=404, detail="Event not found")
    if payload.description is not None:
        e.description = payload.description
    if getattr(payload, 'page', None) is not None:
        e.page = payload.page
    db.add(e)
    db.commit()
    db.refresh(e)
    return {"id": e.id, "page": e.page, "description": e.description}
