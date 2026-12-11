"""The five checks from SPEC.md. Run: python -m unittest test_checks -v"""
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = "marks_report.py"


def run(csv_path):
    return subprocess.run([sys.executable, SCRIPT, csv_path],
                          capture_output=True, text=True)


def line_for(output, student_id):
    return next(l for l in output.splitlines() if l.startswith(student_id))


class Checks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run("marks.csv")

    def test_1_normal_student(self):
        self.assertIn("91.25  A", line_for(self.result.stdout, "S001"))

    def test_2_just_below_boundary_not_rounded_up(self):
        self.assertIn("89.50  B", line_for(self.result.stdout, "S004"))

    def test_3_exact_boundary(self):
        self.assertIn("80.00  B", line_for(self.result.stdout, "S010"))

    def test_4_missing_mark(self):
        self.assertIn("76.00  C", line_for(self.result.stdout, "S006"))
        self.assertIn("S006: midterm missing", self.result.stderr)

    def test_5a_mark_above_100(self):
        self.assertIn("96.67  A", line_for(self.result.stdout, "S008"))
        self.assertIn("S008: assignment out of range", self.result.stderr)

    def test_5b_empty_file(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "empty.csv")
            open(path, "w").close()
            result = run(path)
        self.assertEqual(result.returncode, 1)
        self.assertIn("No student data found", result.stdout)


if __name__ == "__main__":
    unittest.main()
