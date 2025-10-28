"""Database module for the IMS application."""
import os
from contextlib import contextmanager
from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.declarative import declarative_base

# Get database path from environment variable or use default
DB_PATH = os.getenv("DB_PATH", "data/inventory.db")
DATABASE_URL = f"sqlite:///{DB_PATH}"

# Create the engine
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for all models
Base = declarative_base()

@contextmanager
def get_db() -> Generator[Session, None, None]:
    """Provide a transactional scope around a series of operations."""
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()

def init_db() -> None:
    """Initialize the database, creating all tables."""
    # Create database directory if it doesn't exist
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    
    # All models are in __init__.py
    from . import User, Product, Supplier, Order, OrderItem  # noqa: F401
    
    # Create all tables
    Base.metadata.create_all(bind=engine)