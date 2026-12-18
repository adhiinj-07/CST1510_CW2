import unittest
import sqlite3

from app_model.schema import create_user_table
from pathlib import Path
from tempfile import TemporaryDirectory
from app_model.records import load_csv, count_records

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