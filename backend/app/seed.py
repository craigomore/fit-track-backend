"""Seed sample data into the database if empty."""
from datetime import datetime, timedelta
from .db import make_engine, make_session_factory
from .models import Category, Exercise, Workout, Base


def run_seed_if_needed(db_path: str):
    engine = make_engine(db_path)
    Session = make_session_factory(engine)
    session = Session()
    try:
        existing = session.query(Category).count()
        if existing > 0:
            print("Seed: existing data found, skipping seeding.")
            return

        print("Seeding sample data...")
        # Create sample categories and exercises
        strength = Category(name="Strength")
        cardio = Category(name="Cardio")
        session.add_all([strength, cardio])
        session.commit()

        pushups = Exercise(name="Push Ups", category_id=strength.id)
        squat = Exercise(name="Back Squat", category_id=strength.id)
        run_ex = Exercise(name="5K Run", category_id=cardio.id)
        session.add_all([pushups, squat, run_ex])
        session.commit()

        # Add a few workouts
        now = datetime.utcnow()
        w1 = Workout(exercise_id=pushups.id, date=now - timedelta(days=3), sets=4, reps=12, weight=0.0, notes="Felt good")
        w2 = Workout(exercise_id=squat.id, date=now - timedelta(days=2), sets=5, reps=5, weight=135.0, notes="Warmup included")
        w3 = Workout(exercise_id=run_ex.id, date=now - timedelta(days=1), sets=1, reps=1, weight=0.0, notes="5K time trial")
        session.add_all([w1, w2, w3])
        session.commit()
        print("Seeding finished.")
    finally:
        session.close()
