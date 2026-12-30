import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONSOLE = ROOT / "console.py"


class ConsoleExportTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tempdir.cleanup)
        self.db = Path(self.tempdir.name) / "reports.sqlite"

    def run_console(self, *args):
        return subprocess.run(
            [sys.executable, str(CONSOLE), "--db", str(self.db), *args],
            cwd=ROOT,
            check=True,
            capture_output=True,
        )

    def test_export_writes_csv_line_endings_once(self):
        self.run_console("schedule", 'Weekly, "orders"', "1700000000")

        result = self.run_console("export")

        self.assertEqual(
            result.stdout,
            b'id,report,scheduled_at\r\n1,"Weekly, ""orders""",1700000000\r\n',
        )
        rows = list(csv.reader(result.stdout.decode("utf-8").splitlines(keepends=True)))
        self.assertEqual(rows[0], ["id", "report", "scheduled_at"])
        self.assertEqual(rows[1], ["1", 'Weekly, "orders"', "1700000000"])

    def test_export_with_no_deliveries_writes_only_the_header(self):
        result = self.run_console("export")

        self.assertEqual(result.stdout, b"id,report,scheduled_at\r\n")


if __name__ == "__main__":
    unittest.main()
