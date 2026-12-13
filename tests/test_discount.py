import io
import sqlite3
import unittest
from pathlib import Path

from discount import FIELDS, parse_day, preview


class Terms(unittest.TestCase):
    row = "A,2026-12-01,2026-12-10,2026-12-20,125025,200"

    def run_batch(self, day, *rows):
        data = "\n".join([",".join(FIELDS), *rows])
        return preview(io.StringIO(data), parse_day(day))

    def test_deadline_half_up(self):
        self.assertEqual(self.run_batch("2026-12-10", self.row)["discount"], 2501)

    def test_due_and_overdue(self):
        for day, status in [("2026-12-20", "expired"), ("2026-12-21", "overdue")]:
            report = self.run_batch(day, self.row)
            self.assertEqual(report["invoices"]["A"], dict(status=status, discount=0, net=125025))

    def test_future(self):
        self.assertEqual(self.run_batch("2026-11-30", self.row)["gross"], 0)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            self.run_batch("2026-12-01", self.row, self.row)

    def test_invalid_terms(self):
        for field, replacement in [("12-10", "12-31"), ("12-01", "02-30"),
                                   ("125025", "0"), (",200", ",10001")]:
            with self.assertRaises(ValueError):
                self.run_batch("2026-12-01", self.row.replace(field, replacement))

    def test_sample(self):
        with open("examples/open.csv") as data:
            report = preview(data, parse_day("2026-12-13"))
        self.assertEqual(report["net"], 197524)

    def test_schema(self):
        db = sqlite3.connect(":memory:")
        db.executescript(Path("migrations/001_invoices.sql").read_text())
        with self.assertRaises(sqlite3.IntegrityError):
            db.execute("INSERT INTO open_invoice VALUES (?,?,?,?,?,?)", self.row.replace(",200", ",10001").split(","))
        db.close()
