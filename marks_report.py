"""Print each student's average from a CSV of marks.

Usage: python marks_report.py marks.csv
"""
import csv
import sys

MARK_COLUMNS = ["quiz", "midterm", "assignment", "final"]


def parse_mark(raw):
    """Return the mark as a float, or None if it is unusable."""
    raw = (raw or "").strip()
    try:
        value = float(raw)
    except ValueError:
        return None
    if value < 0 or value > 100:
        return None
    return value


def average_of(row):
    marks = [parse_mark(row.get(c)) for c in MARK_COLUMNS]
    marks = [m for m in marks if m is not None]
    return sum(marks) / len(marks) if marks else None


def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print(f"{'ID':<6}{'Name':<18}{'Average':>8}")
    for row in rows:
        avg = average_of(row)
        shown = "N/A" if avg is None else f"{avg:.2f}"
        print(f"{row['student_id']:<6}{row['name']:<18}{shown:>8}")


if __name__ == "__main__":
    main(sys.argv[1])
