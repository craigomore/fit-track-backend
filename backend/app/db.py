"""Database utilities: engine and session factory."""
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


def get_sqlite_url(db_path: str) -> str:
    # Ensure directory exists
    path = os.path.abspath(db_path)
    return f"sqlite:///{path}"


def make_engine(db_path: str, echo: bool = False):
    url = get_sqlite_url(db_path)
    engine = create_engine(url, connect_args={"check_same_thread": False}, echo=echo)
    return engine


def make_session_factory(engine):
    return sessionmaker(bind=engine, autoflush=False, autocommit=False)
