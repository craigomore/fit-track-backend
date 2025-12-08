"""SQLAlchemy models for FitTrack."""
from datetime import datetime
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Float, Text
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()


class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)
    exercises = relationship("Exercise", back_populates="category", cascade="all, delete-orphan")


class Exercise(Base):
    __tablename__ = "exercises"
    id = Column(Integer, primary_key=True)
    name = Column(String(150), nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    category = relationship("Category", back_populates="exercises")
    workouts = relationship("Workout", back_populates="exercise", cascade="all, delete-orphan")


class Workout(Base):
    __tablename__ = "workouts"
    id = Column(Integer, primary_key=True)
    exercise_id = Column(Integer, ForeignKey("exercises.id"), nullable=False)
    date = Column(DateTime, default=datetime.utcnow, nullable=False)
    sets = Column(Integer, default=3)
    reps = Column(Integer, default=8)
    weight = Column(Float, default=0.0)
    notes = Column(Text, default="")

    exercise = relationship("Exercise", back_populates="workouts")
