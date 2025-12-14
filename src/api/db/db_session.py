import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlmodel import SQLModel

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError(
        "DATABASE_URL is not set. Copy .env.example to .env and fill values.")

engine = create_engine(DATABASE_URL, future=True)
SessionLocal = sessionmaker(
    bind=engine, autoflush=False, autocommit=False, future=True)


def test_connection():
    """Return 1 if connection works. Raises on failure."""
    with engine.connect() as conn:
        res = conn.execute(text("SELECT 1"))
        return res.scalar()


def create_tables():
    """Create tables based on SQLModel models.

    Uses metadata.create_all for SQLModel tables.
    """
    SQLModel.metadata.create_all(engine)


'''
def seed_initial_data():
    """Insert initial data if tables are empty (idempotent).

    Uses the app database connection (DATABASE_URL). This is safe to call
    after `create_tables()`; it will not duplicate rows on repeated runs.
    """
    # import locally to avoid circular imports at module import time
    from src.models import Event
    with SessionLocal() as session:
        # check if any events table exists and has rows
        try:
            existing = session.execute(text("SELECT COUNT(1) FROM events")).scalar()
        except Exception:
            # table might not exist yet
            existing = 0
        if existing and existing > 0:
            return
        sample = [
            Event(page="/home", description="Home page visit"),
            Event(page="/about", description="About page visit"),
        ]
        session.add_all(sample)
        session.commit()
'''