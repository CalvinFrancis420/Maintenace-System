import unittest
from datetime import date
import sqlite3

from examples.form_validation import iso_date, required_text, validate_date_range
from examples.sqlite_demo import initialize, list_work_orders


class FormValidationTests(unittest.TestCase):
    def test_required_text_trims_input(self):
        self.assertEqual(required_text("  Pump inspection  ", "Title"), "Pump inspection")

    def test_required_text_rejects_blank(self):
        with self.assertRaisesRegex(ValueError, "Title is required"):
            required_text("  ", "Title")

    def test_iso_date_parses_iso_format(self):
        self.assertEqual(iso_date("2026-12-08"), date(2026, 12, 8))

    def test_iso_date_rejects_invalid_date(self):
        with self.assertRaisesRegex(ValueError, "YYYY-MM-DD"):
            iso_date("08/12/2026")

    def test_date_range_accepts_same_day(self):
        self.assertEqual(
            validate_date_range("2026-12-08", "2026-12-08"),
            (date(2026, 12, 8), date(2026, 12, 8)),
        )

    def test_date_range_rejects_end_before_start(self):
        with self.assertRaisesRegex(ValueError, "on or after"):
            validate_date_range("2026-12-09", "2026-12-08")

    def test_sqlite_demo_seeds_and_orders_synthetic_rows(self):
        with sqlite3.connect(":memory:") as connection:
            initialize(connection)
            rows = list_work_orders(connection)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0][1:], ("Sample pump", "2026-12-08", "Planned"))


if __name__ == "__main__":
    unittest.main()

