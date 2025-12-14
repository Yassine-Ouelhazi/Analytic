from fastapi import APIRouter
from .models import (
    Event as eventModel,
    EventListSchema,
    EventCreateSchema,
    EventUpdateSchema
)

router = APIRouter()

#list view
#HTTP Get 'api/events/' endpoints
@router.get("/")
def read_events() -> EventListSchema:
    return {
        # using dicts to simulate data retrieval, each eventModel have it's own id
        "events": [{'id': 1}, {'id': 2}, {'id': 3}],
        # res is a list of integers no neew to use dics beacause we already simulate data retrieval
        "res": [3,4,5]
    }
    

@router.get("/{event_id}")
def read_event(event_id: int) -> eventModel:
    return {
        'id': event_id
    }

#Create view
#HTTP Post 'api/events/' endpoints
@router.post("/")
def create_event(payload: EventCreateSchema) -> eventModel:
    # {'id': 123} with eventModel works yet it's not what we want every time
    # we want to return data that we receive now it's a {'page' : str}
    # incomingSchema payload = EventCreateSchema
    # return {'id': 123, 'page': payload.page}
    data = payload.model_dump()  # data is a dict simulating eventModel
    return {'id': 123, **data}

#update view
#HTTP Post 'api/events/' endpoints
@router.put("/{event_id}")
def update_event(event_id: int, payload: EventUpdateSchema) -> eventModel:
    return {'id': 124}