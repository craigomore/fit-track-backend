"""Simple migration runner.

This runner executes python migration files from the `migrations` folder.
Each migration should expose an `upgrade(engine)` function.

Applied migrations are recorded in a simple `migrations` table in the sqlite DB.
"""
import os
import importlib.util
from sqlalchemy import Table, Column, String, MetaData

from .db import make_engine


def _ensure_migrations_table(engine):
    meta = MetaData()
    migrations = Table(
        "migrations",
        meta,
        Column("name", String, primary_key=True),
    )
    meta.create_all(engine)
    return migrations


def _applied(engine):
    # read applied migrations
    conn = engine.connect()
    res = conn.execute("SELECT name FROM migrations")
    rows = [r[0] for r in res.fetchall()]
    conn.close()
    return set(rows)


def _apply_migration(engine, migration_path, migration_name):
    spec = importlib.util.spec_from_file_location(migration_name, migration_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if hasattr(mod, "upgrade"):
        print(f"Applying migration: {migration_name}")
        mod.upgrade(engine)
        # record migration
        conn = engine.connect()
        conn.execute("INSERT INTO migrations (name) VALUES (:name)", {"name": migration_name})
        conn.close()
    else:
        print(f"Migration {migration_name} has no upgrade(engine) function; skipping.")


def run_migrations(db_path: str):
    migrations_dir = os.path.join(os.path.dirname(__file__), "migrations")
    engine = make_engine(db_path)
    # ensure migrations table
    _ensure_migrations_table(engine)
    applied = _applied(engine)

    files = sorted([f for f in os.listdir(migrations_dir) if f.endswith(".py")])
    for fname in files:
        if fname in applied:
            continue
        path = os.path.join(migrations_dir, fname)
        _apply_migration(engine, path, fname)
