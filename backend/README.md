# FitTrack Backend

This backend is a FastAPI application using SQLAlchemy and SQLite. It provides CRUD APIs for Categories, Exercises and Workouts.

Quick start

1. Create a Python environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the app (this will run migrations and seed sample data on first run):

```bash
python3 main.py
```

The API will be available at http://127.0.0.1:8000

Routes:
- GET /categories
- POST /categories
- GET /categories/{id}
- PUT /categories/{id}
- DELETE /categories/{id}

- GET /exercises
- POST /exercises
- GET /exercises/{id}
- PUT /exercises/{id}
- DELETE /exercises/{id}

- GET /workouts
- POST /workouts
- GET /workouts/{id}
- PUT /workouts/{id}
- DELETE /workouts/{id}

If you need a prebuilt sqlite file, run the app once to generate `fittrack.db` in this folder.
