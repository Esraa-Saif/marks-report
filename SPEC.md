# Spec: Student Marks Report

## What it does
Reads `marks.csv` (columns: student_id, name, quiz, midterm, assignment, final)
and prints one line per student: id, name, average, letter grade.

## Rules
- Average = simple mean of the valid marks (no weighting).
- Grade is computed from the unrounded average; display uses 2 decimals.
- Bands: >=90 A, >=80 B, >=70 C, >=60 D, below 60 F.
- A student with no valid marks at all prints N/A for average and grade.
- Warnings go to stderr so the report on stdout stays clean.

## Edge cases
1. Empty file (or header only): print "No student data found", exit code 1.
2. Missing mark: skip it, average the remaining marks, print a warning.
3. Mark above 100 (or below 0, or not a number): treat as invalid, skip it,
   print a warning.

## Checks (using marks.csv)
1. S001 -> 91.25, A
2. S004 -> 89.50, B (just under the A boundary; must not round up)
3. S010 -> 80.00, B (exactly on the boundary)
4. S006 (missing midterm) -> 76.00, C, plus a warning
5. S008 (assignment 105) -> 96.67, A, plus a warning; an empty file exits with code 1
