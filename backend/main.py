"""Entry point for the FitTrack backend.

Running `python3 main.py` will run migrations, seed sample data (if needed),
and start the FastAPI server.
"""
import os
import uvicorn

from app import api
from app.migrate import run_migrations
from app.seed import run_seed_if_needed


def main():
    db_path = os.path.join(os.path.dirname(__file__), "fittrack.db")
    # Run migrations and seed before starting
    run_migrations(db_path)
    run_seed_if_needed(db_path)

    uvicorn.run(api.app, host="127.0.0.1", port=8000)


if __name__ == "__main__":
    main()
