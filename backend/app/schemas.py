"""Pydantic schemas for request/response validation."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class CategoryBase(BaseModel):
    name: str


class CategoryCreate(CategoryBase):
    pass


class CategoryRead(CategoryBase):
    id: int

    class Config:
        orm_mode = True


class ExerciseBase(BaseModel):
    name: str
    category_id: int


class ExerciseCreate(ExerciseBase):
    pass


class ExerciseRead(ExerciseBase):
    id: int

    class Config:
        orm_mode = True


class WorkoutBase(BaseModel):
    exercise_id: int
    date: Optional[datetime] = None
    sets: Optional[int] = 3
    reps: Optional[int] = 8
    weight: Optional[float] = 0.0
    notes: Optional[str] = ""


class WorkoutCreate(WorkoutBase):
    pass


class WorkoutRead(WorkoutBase):
    id: int

    class Config:
        orm_mode = True
