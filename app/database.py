
import sqlite3
import json
import os
from pathlib import Path

from app.config import DATABASE_PATH


# Database location
if os.environ.get("VERCEL"):
    DB_PATH = Path("/tmp/stratova.db")
else:
    DB_PATH = Path(DATABASE_PATH)


def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(
        str(DB_PATH),
        timeout=30
    )

    connection.row_factory = sqlite3.Row

    # Ensure the table exists before any database operation
    connection.execute("""
        CREATE TABLE IF NOT EXISTS strategies (
            id TEXT PRIMARY KEY,
            created_at TEXT,
            idea TEXT,
            industry TEXT,
            status TEXT,
            data_json TEXT
        )
    """)

    connection.commit()

    return connection


def init_db():
    with connect() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS strategies (
                id TEXT PRIMARY KEY,
                created_at TEXT,
                idea TEXT,
                industry TEXT,
                status TEXT,
                data_json TEXT
            )
        """)
        connection.commit()


def save_strategy(i, t, idea, industry, status, data):
    with connect() as connection:
        connection.execute(
            """
            INSERT OR REPLACE INTO strategies
            (id, created_at, idea, industry, status, data_json)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                i,
                t,
                idea,
                industry,
                status,
                json.dumps(data, ensure_ascii=False)
            )
        )
        connection.commit()


def update_strategy(i, status, data):
    with connect() as connection:
        connection.execute(
            """
            UPDATE strategies
            SET status = ?, data_json = ?
            WHERE id = ?
            """,
            (
                status,
                json.dumps(data, ensure_ascii=False),
                i
            )
        )
        connection.commit()


def get_strategy(i):
    with connect() as connection:
        record = connection.execute(
            "SELECT * FROM strategies WHERE id = ?",
            (i,)
        ).fetchone()

    if not record:
        return None

    result = dict(record)
    result["data"] = json.loads(result.pop("data_json"))

    return result


def list_strategies(limit=30):
    with connect() as connection:
        records = connection.execute(
            """
            SELECT id, created_at, idea, industry, status
            FROM strategies
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (limit,)
        ).fetchall()

    return [dict(record) for record in records]
