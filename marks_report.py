"""Print each student's average and letter grade from a CSV of marks.

Usage: python marks_report.py marks.csv
Rules are in SPEC.md.
"""
import csv
import sys

MARK_COLUMNS = ["quiz", "midterm", "assignment", "final"]
BANDS = [(90, "A"), (80, "B"), (70, "C"), (60, "D")]


def letter_grade(average):
    """Grade from the unrounded average."""
    for minimum, letter in BANDS:
        if average >= minimum:
            return letter
    return "F"


def parse_mark(raw):
    """Return (mark, problem). mark is None when the value is unusable."""
    raw = (raw or "").strip()
    if raw == "":
        return None, "missing"
    try:
        value = float(raw)
    except ValueError:
        return None, f"not a number ({raw!r})"
    if value < 0 or value > 100:
        return None, f"out of range ({raw})"
    return value, None


def process_row(row):
    """Return (average or None, list of warning strings) for one student."""
    marks, warnings = [], []
    for column in MARK_COLUMNS:
        mark, problem = parse_mark(row.get(column))
        if problem:
            warnings.append(f"{row['student_id']}: {column} {problem}, skipped")
        else:
            marks.append(mark)
    average = sum(marks) / len(marks) if marks else None
    return average, warnings


def main(argv):
    if len(argv) != 2:
        print("Usage: python marks_report.py marks.csv", file=sys.stderr)
        return 2
    try:
        with open(argv[1], newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"File not found: {argv[1]}", file=sys.stderr)
        return 2
    if not rows:
        print("No student data found")
        return 1

    print(f"{'ID':<6}{'Name':<18}{'Average':>8}  Grade")
    for row in rows:
        average, warnings = process_row(row)
        for w in warnings:
            print(f"WARNING {w}", file=sys.stderr)
        if average is None:
            print(f"{row['student_id']:<6}{row['name']:<18}{'N/A':>8}  N/A")
        else:
            print(f"{row['student_id']:<6}{row['name']:<18}"
                  f"{average:>8.2f}  {letter_grade(average)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
