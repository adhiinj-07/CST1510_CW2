import unittest
import sqlite3

from app_model.schema import create_user_table
from pathlib import Path
from tempfile import TemporaryDirectory
from app_model.records import load_csv, count_records, create_record, read_record
class TestDatabase(unittest.TestCase):

    def test_create_user_table(self):
        conn = sqlite3.connect(":memory:")

        try:
            create_user_table(conn)

            result = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name='users'"
            ).fetchone()

            self.assertIsNotNone(result)
            self.assertEqual(result[0], "users")

        finally:
            conn.close()

    def test_load_csv(self):
        with TemporaryDirectory() as folder:
            csv_file = Path(folder) / "test.csv"

            csv_file.write_text(
                "name,value\nItem1,10\nItem2,20\n",
                encoding="utf-8"
            )

            conn = sqlite3.connect(":memory:")

            try:
                load_csv(conn, csv_file)

                total = count_records(conn)

                self.assertEqual(total, 2)

            finally:
                conn.close()

    def test_create_record(self):
        conn = sqlite3.connect(":memory:")

        try:
            conn.execute("""
                CREATE TABLE records (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    data_json TEXT NOT NULL
                )
            """)

            earthquake = {
                "place": "Test Earthquake",
                "mag": 5.2,
                "depth_km": 10.0
            }

            record_id = create_record(conn, earthquake)

            self.assertIsNotNone(record_id)

            saved_record = read_record(conn, record_id)

            self.assertEqual(saved_record, earthquake)

        finally:
            conn.close()