"""CRUD helpers using SQLAlchemy sessions."""
from sqlalchemy.exc import NoResultFound
from sqlalchemy.orm import Session
from . import models


def get_categories(db: Session):
    return db.query(models.Category).order_by(models.Category.name).all()


def get_category(db: Session, category_id: int):
    return db.query(models.Category).filter(models.Category.id == category_id).first()


def create_category(db: Session, name: str):
    cat = models.Category(name=name)
    db.add(cat)
    db.commit()
    db.refresh(cat)
    return cat


def update_category(db: Session, category_id: int, name: str):
    cat = get_category(db, category_id)
    if not cat:
        return None
    cat.name = name
    db.commit()
    db.refresh(cat)
    return cat


def delete_category(db: Session, category_id: int):
    cat = get_category(db, category_id)
    if not cat:
        return False
    db.delete(cat)
    db.commit()
    return True


# Exercises
def get_exercises(db: Session):
    return db.query(models.Exercise).order_by(models.Exercise.name).all()


def get_exercise(db: Session, exercise_id: int):
    return db.query(models.Exercise).filter(models.Exercise.id == exercise_id).first()


def create_exercise(db: Session, name: str, category_id: int):
    ex = models.Exercise(name=name, category_id=category_id)
    db.add(ex)
    db.commit()
    db.refresh(ex)
    return ex


def update_exercise(db: Session, exercise_id: int, name: str, category_id: int):
    ex = get_exercise(db, exercise_id)
    if not ex:
        return None
    ex.name = name
    ex.category_id = category_id
    db.commit()
    db.refresh(ex)
    return ex


def delete_exercise(db: Session, exercise_id: int):
    ex = get_exercise(db, exercise_id)
    if not ex:
        return False
    db.delete(ex)
    db.commit()
    return True


# Workouts
def get_workouts(db: Session, limit: int = 100):
    return db.query(models.Workout).order_by(models.Workout.date.desc()).limit(limit).all()


def get_workout(db: Session, workout_id: int):
    return db.query(models.Workout).filter(models.Workout.id == workout_id).first()


def create_workout(db: Session, exercise_id: int, date, sets, reps, weight, notes: str):
    w = models.Workout(exercise_id=exercise_id, date=date, sets=sets, reps=reps, weight=weight, notes=notes)
    db.add(w)
    db.commit()
    db.refresh(w)
    return w


def update_workout(db: Session, workout_id: int, **fields):
    w = get_workout(db, workout_id)
    if not w:
        return None
    for k, v in fields.items():
        if hasattr(w, k) and v is not None:
            setattr(w, k, v)
    db.commit()
    db.refresh(w)
    return w


def delete_workout(db: Session, workout_id: int):
    w = get_workout(db, workout_id)
    if not w:
        return False
    db.delete(w)
    db.commit()
    return True
