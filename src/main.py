import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from typing import Union
from dotenv import load_dotenv

from src.api.events.routing import router as event_router

load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup tasks
    print("Starting up...")
    
    # import and run DB setup if env variable is set
    if os.getenv("RUN_DB_SETUP", "").lower() in ("1", "true", "yes"):
        from src.api.db.db_config import run_db_setup
        run_db_setup()
    
    print("Startup complete.")
    
    yield # app is running, serving requests
    
    # shutdown tasks
    print("Shutting down...")
    # performing cleanup if needed
    print("Shutdown complete.")

app = FastAPI(lifespan=lifespan)
app.include_router(event_router, prefix='/api/events')


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}


@app.get("/healthz")
def read_api_health():
    #app healthcheck endpoint
    return {"Status": "okay"}
