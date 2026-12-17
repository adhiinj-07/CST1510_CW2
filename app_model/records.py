import csv
import json


def load_csv(conn, csv_file):
    """Load CSV records into the SQLite database."""

    conn.execute("""
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data_json TEXT NOT NULL
        )
    """)

    with open(csv_file, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file has no column headings.")

        rows = [
            (json.dumps(row),)
            for row in reader
        ]

    conn.executemany(
        "INSERT INTO records (data_json) VALUES (?)",
        rows
    )

    conn.commit()


def count_records(conn):
    """Count the records stored in SQLite."""

    cursor = conn.execute("SELECT COUNT(*) FROM records")

    return cursor.fetchone()[0]