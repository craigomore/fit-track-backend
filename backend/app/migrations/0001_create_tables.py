"""Initial migration: create tables for categories, exercises, workouts."""
def upgrade(engine):
    from ..models import Base

    # Create all tables defined in models
    Base.metadata.create_all(engine)
