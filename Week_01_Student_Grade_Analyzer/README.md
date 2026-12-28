# Student Grade Analyzer Using Python

## Overview
A simple Python application that analyzes student marks and generates an academic performance report. It calculates total and average marks, assigns grades, and determines pass or fail status based on individual subject performance.

## Features
- Accepts student name and subject marks as input.
- Calculates total and average marks.
- Assigns grades based on average marks.
- Determines pass or fail status.
- Identifies subjects with marks below the passing threshold.
- Validates subject count and marks input.
- Generates a student performance report.

## Grading Criteria

| Average Marks | Grade |
|---|---|
| 90–100 | A+ |
| 80–89 | A |
| 70–79 | B |
| 60–69 | C |
| 50–59 | D |
| Below 50 | F |

A student passes only if all subjects have marks of 35 or above.

## Technologies Used
- Python
- unittest

## Project Structure
```text
Week_01_Student_Grade_Analyzer/
├── student_grade_analyzer.py
├── README.md
└── tests/
    └── test_grade_analyzer.py
```

## How to Run

Run the application using:

```bash
python student_grade_analyzer.py
```

## Testing

Run the automated tests using:

```bash
python -m unittest discover -s tests -v
```

## Purpose
This project was developed as part of the Codomax AI & ML Internship to practice Python fundamentals, functions, loops, conditionals, lists, dictionaries, input validation, and basic software testing.
