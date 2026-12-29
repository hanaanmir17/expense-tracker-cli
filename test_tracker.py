import contextlib
import io
import os
import tempfile
import unittest
from unittest import mock

import tracker


class TrackerTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(folder.name)

    def run_cli(self, *args):
        output = io.StringIO()
        with mock.patch("sys.argv", ["tracker.py", *args]), contextlib.redirect_stdout(output):
            tracker.main()
        return output.getvalue()

    def test_summary_totals_by_category(self):
        self.run_cli("add", "food", "12.50", "lunch")
        self.run_cli("add", "food", "2.50")
        self.assertIn("15.00", self.run_cli("summary"))

    def test_invalid_amount_is_rejected_and_not_saved(self):
        self.run_cli("add", "food", "10")
        for amount in ("abc", "12,50", "nan", "inf"):
            with self.subTest(amount=amount):
                self.assertIn("Invalid amount", self.run_cli("add", "food", amount))
        self.assertEqual(len(tracker.read_expenses()), 1)
        self.assertIn("10.00", self.run_cli("summary"))


if __name__ == "__main__":
    unittest.main()
