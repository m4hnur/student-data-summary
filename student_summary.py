import csv
from pathlib import Path

PASS_THRESHOLD = 50.0


def load_student_data(filepath: str) -> list[dict]:
    """Load and validate student records from a CSV file."""
    students = []
    file_path = Path(filepath)

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset '{filepath}' not found.")

    with file_path.open(mode="r", encoding="utf-8", newline="") as file:
        for row_num, row in enumerate(csv.DictReader(file), start=2):
            try:
                mark = float(row["mark"])
                status = "Pass" if mark >= PASS_THRESHOLD else "Fail"
                students.append({
                    "id": row["student_id"].strip(),
                    "name": row["name"].strip(),
                    "mark": mark,
                    "status": status,
                })
            except (ValueError, KeyError):
                print(f"Warning (Row {row_num}): Invalid record skipped.")
    return students


def calculate_summary(students: list[dict]) -> dict:
    """Compute cohort total, average mark, and pass/fail counts."""
    total = len(students)
    if total == 0:
        return {"total": 0, "average": 0.0, "passed": 0, "failed": 0}

    avg = sum(s["mark"] for s in students) / total
    passed = sum(1 for s in students if s["status"] == "Pass")
    return {"total": total, "average": round(avg, 2), "passed": passed, "failed": total - passed}


def display_report(students: list[dict], summary: dict) -> None:
    """Display individual student records and the overall summary."""
    print(f"\n{'ID':<8} {'Name':<18} {'Mark':<8} {'Status':<8}")
    print("-" * 44)
    for s in students:
        print(f"{s['id']:<8} {s['name']:<18} {s['mark']:<8.1f} {s['status']:<8}")

    print("-" * 44)
    print(f"Total Students: {summary['total']} | Average Mark: {summary['average']:.2f}")
    print(f"Passed: {summary['passed']} | Failed: {summary['failed']}\n")


def main() -> None:
    try:
        records = load_student_data("students.csv")
        if not records:
            print("No valid student records found.")
            return
        display_report(records, calculate_summary(records))
    except FileNotFoundError as err:
        print(f"Error: {err}")


if __name__ == "__main__":
    main()
# Verified cohort summary feature
