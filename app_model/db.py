import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "DATA" / "app.db"

def connect_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    return conn