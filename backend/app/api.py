"""FastAPI application and routes for FitTrack."""
from fastapi import FastAPI, HTTPException, Depends
from typing import List
from datetime import datetime

from .db import make_engine, make_session_factory
from . import models, crud, schemas

app = FastAPI(title="FitTrack API")


def get_db():
    engine = make_engine("./fittrack.db")
    Session = make_session_factory(engine)
    db = Session()
    try:
        yield db
    finally:
        db.close()


@app.get("/", summary="API root")
def root():
    return {"message": "FitTrack API is running"}


### Categories
@app.get("/categories", response_model=List[schemas.CategoryRead])
def list_categories(db=Depends(get_db)):
    return crud.get_categories(db)


@app.post("/categories", response_model=schemas.CategoryRead)
def create_category(payload: schemas.CategoryCreate, db=Depends(get_db)):
    return crud.create_category(db, name=payload.name)


@app.get("/categories/{category_id}", response_model=schemas.CategoryRead)
def read_category(category_id: int, db=Depends(get_db)):
    c = crud.get_category(db, category_id)
    if not c:
        raise HTTPException(status_code=404, detail="Category not found")
    return c


@app.put("/categories/{category_id}", response_model=schemas.CategoryRead)
def update_category(category_id: int, payload: schemas.CategoryCreate, db=Depends(get_db)):
    c = crud.update_category(db, category_id, name=payload.name)
    if not c:
        raise HTTPException(status_code=404, detail="Category not found")
    return c


@app.delete("/categories/{category_id}")
def delete_category(category_id: int, db=Depends(get_db)):
    ok = crud.delete_category(db, category_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Category not found")
    return {"ok": True}


### Exercises
@app.get("/exercises", response_model=List[schemas.ExerciseRead])
def list_exercises(db=Depends(get_db)):
    return crud.get_exercises(db)


@app.post("/exercises", response_model=schemas.ExerciseRead)
def create_exercise(payload: schemas.ExerciseCreate, db=Depends(get_db)):
    # ensure category exists
    cat = crud.get_category(db, payload.category_id)
    if not cat:
        raise HTTPException(status_code=400, detail="Category does not exist")
    return crud.create_exercise(db, name=payload.name, category_id=payload.category_id)


@app.get("/exercises/{exercise_id}", response_model=schemas.ExerciseRead)
def read_exercise(exercise_id: int, db=Depends(get_db)):
    ex = crud.get_exercise(db, exercise_id)
    if not ex:
        raise HTTPException(status_code=404, detail="Exercise not found")
    return ex


@app.put("/exercises/{exercise_id}", response_model=schemas.ExerciseRead)
def update_exercise(exercise_id: int, payload: schemas.ExerciseCreate, db=Depends(get_db)):
    ex = crud.update_exercise(db, exercise_id, payload.name, payload.category_id)
    if not ex:
        raise HTTPException(status_code=404, detail="Exercise not found")
    return ex


@app.delete("/exercises/{exercise_id}")
def delete_exercise(exercise_id: int, db=Depends(get_db)):
    ok = crud.delete_exercise(db, exercise_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Exercise not found")
    return {"ok": True}


### Workouts
@app.get("/workouts", response_model=List[schemas.WorkoutRead])
def list_workouts(limit: int = 100, db=Depends(get_db)):
    return crud.get_workouts(db, limit=limit)


@app.post("/workouts", response_model=schemas.WorkoutRead)
def create_workout(payload: schemas.WorkoutCreate, db=Depends(get_db)):
    ex = crud.get_exercise(db, payload.exercise_id)
    if not ex:
        raise HTTPException(status_code=400, detail="Exercise does not exist")
    date = payload.date if payload.date is not None else datetime.utcnow()
    return crud.create_workout(db, exercise_id=payload.exercise_id, date=date, sets=payload.sets, reps=payload.reps, weight=payload.weight, notes=payload.notes)


@app.get("/workouts/{workout_id}", response_model=schemas.WorkoutRead)
def read_workout(workout_id: int, db=Depends(get_db)):
    w = crud.get_workout(db, workout_id)
    if not w:
        raise HTTPException(status_code=404, detail="Workout not found")
    return w


@app.put("/workouts/{workout_id}", response_model=schemas.WorkoutRead)
def update_workout(workout_id: int, payload: schemas.WorkoutCreate, db=Depends(get_db)):
    w = crud.update_workout(db, workout_id, exercise_id=payload.exercise_id, date=payload.date, sets=payload.sets, reps=payload.reps, weight=payload.weight, notes=payload.notes)
    if not w:
        raise HTTPException(status_code=404, detail="Workout not found")
    return w


@app.delete("/workouts/{workout_id}")
def delete_workout(workout_id: int, db=Depends(get_db)):
    ok = crud.delete_workout(db, workout_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Workout not found")
    return {"ok": True}
