import csv
from pathlib import Path

PASS_THRESHOLD = 50.0
MIN_MARK = 0.0
MAX_MARK = 100.0


def load_student_data(filepath: str) -> list[dict]:
    """Load and validate student records from a CSV file."""
    students = []
    file_path = Path(filepath)

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset '{filepath}' not found.")

    with file_path.open(mode="r", encoding="utf-8", newline="") as file:
        for row_num, row in enumerate(csv.DictReader(file), start=2):
            try:
                student_id = (row["student_id"] or "").strip()
                name = (row["name"] or "").strip()
                mark = float(row["mark"])

                if not student_id or not name:
                    raise ValueError("Student ID and name cannot be empty.")
                if not MIN_MARK <= mark <= MAX_MARK:
                    raise ValueError(
                        f"Mark {mark} is out of range ({MIN_MARK}-{MAX_MARK})."
                    )

                status = "Pass" if mark >= PASS_THRESHOLD else "Fail"
                students.append({
                    "id": student_id,
                    "name": name,
                    "mark": mark,
                    "status": status,
                })
            except (ValueError, KeyError, AttributeError) as err:
                print(f"Warning (Row {row_num}): Invalid record skipped ({err}).")
    return students


def calculate_summary(students: list[dict]) -> dict:
    """Compute cohort total, average mark, and pass/fail counts."""
    total = len(students)
    if total == 0:
        return {"total": 0, "average": 0.0, "passed": 0, "failed": 0}

    average_mark = sum(student["mark"] for student in students) / total
    passed = sum(1 for student in students if student["status"] == "Pass")
    return {
        "total": total,
        "average": round(average_mark, 2),
        "passed": passed,
        "failed": total - passed,
    }


def display_report(students: list[dict], summary: dict) -> None:
    """Display individual student records and the overall summary."""
    print(f"\n{'ID':<8} {'Name':<18} {'Mark':<8} {'Status':<8}")
    print("-" * 44)
    for student in students:
        print(
            f"{student['id']:<8} {student['name']:<18} "
            f"{student['mark']:<8.1f} {student['status']:<8}"
        )

    print("-" * 44)
    print(
        f"Total Students: {summary['total']} | "
        f"Average Mark: {summary['average']:.2f}"
    )
    print(f"Passed: {summary['passed']} | Failed: {summary['failed']}\n")


def main() -> None:
    """Run the student data summary application."""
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
