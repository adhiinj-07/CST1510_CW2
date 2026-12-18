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
def create_record(conn, record):
    """Add one new record to SQLite."""

    if not isinstance(record, dict) or not record:
        raise ValueError("Record must be a non-empty dictionary.")

    cursor = conn.execute(
        "INSERT INTO records (data_json) VALUES (?)",
        (json.dumps(record),)
    )

    conn.commit()

    return cursor.lastrowid
def read_record(conn, record_id):
    """Read one record from SQLite using its ID."""

    cursor = conn.execute(
        "SELECT data_json FROM records WHERE id = ?",
        (record_id,)
    )

    row = cursor.fetchone()

    if row is None:
        return None

    return json.loads(row[0])
def update_record(conn, record_id, new_data):
    """Update an existing record in SQLite."""

    if not isinstance(new_data, dict) or not new_data:
        raise ValueError("New data must be a non-empty dictionary.")

    cursor = conn.execute(
        "UPDATE records SET data_json = ? WHERE id = ?",
        (json.dumps(new_data), record_id)
    )

    conn.commit()

    return cursor.rowcount > 0

def delete_record(conn, record_id):
    """Delete one record from SQLite using its ID."""

    cursor = conn.execute(
        "DELETE FROM records WHERE id = ?",
        (record_id,)
    )

    conn.commit()

    return cursor.rowcount > 0