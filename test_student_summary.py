import pytest
from student_summary import calculate_summary, load_student_data


def test_normal_case_calculate_summary():
    """Normal case: valid student records return expected summary stats."""
    sample_students = [
        {"id": "S101", "name": "Ayesha Khan", "mark": 84.0, "status": "Pass"},
        {"id": "S102", "name": "Bilal Ahmed", "mark": 46.0, "status": "Fail"},
        {"id": "S103", "name": "Sara Tariq", "mark": 72.0, "status": "Pass"},
    ]
    result = calculate_summary(sample_students)
    assert result == {
        "total": 3,
        "average": 67.33,
        "passed": 2,
        "failed": 1,
    }


def test_boundary_case_pass_threshold_and_empty_list(tmp_path):
    """Boundary case: exact pass mark (50.0) passes and empty list returns zeros."""
    csv_file = tmp_path / "boundary.csv"
    csv_file.write_text(
        "student_id,name,mark\n"
        "S201,Omar Farooq,50\n"
        "S202,Test Zero,0\n"
        "S203,Test Hundred,100\n",
        encoding="utf-8",
    )
    records = load_student_data(str(csv_file))
    assert len(records) == 3
    assert records[0]["status"] == "Pass"
    assert records[1]["status"] == "Fail"
    assert records[2]["status"] == "Pass"

    assert calculate_summary([]) == {
        "total": 0,
        "average": 0.0,
        "passed": 0,
        "failed": 0,
    }


def test_invalid_input_skips_bad_rows(tmp_path):
    """Invalid-input case: out-of-range, non-numeric, and blank rows are skipped."""
    csv_file = tmp_path / "invalid.csv"
    csv_file.write_text(
        "student_id,name,mark\n"
        "S301,Valid Student,75\n"
        "S302,Bad Text,abc\n"
        "S303,Too High,120\n"
        "S304,Negative Mark,-5\n"
        ",Missing ID,60\n",
        encoding="utf-8",
    )
    records = load_student_data(str(csv_file))
    assert len(records) == 1
    assert records[0]["id"] == "S301"


def test_invalid_missing_file_raises_error():
    """Invalid-input case: missing CSV file raises FileNotFoundError."""
    with pytest.raises(FileNotFoundError):
        load_student_data("does_not_exist.csv")
