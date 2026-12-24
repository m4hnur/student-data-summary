# Student Data Summary Application

## Purpose
A Python command-line application that reads student records from a CSV file (`students.csv`), validates marks (0–100), assigns Pass/Fail status (pass threshold: 50.0), and displays a formatted cohort summary including total students, average mark, and pass/fail counts.

## Installation & Setup
1. Ensure **Python 3.10+** is installed.
2. Clone or download this repository.
3. Install `pytest` to run the automated test suite: `pip install pytest`

## How to Use
1. Ensure `students.csv` is in the same folder as `student_summary.py`.
2. Run the application: `python student_summary.py`
3. Run the automated unit tests: `pytest -v`
