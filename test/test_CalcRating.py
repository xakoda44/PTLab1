import pytest

from CalcRating import CalcRating


def test_calc_averages_scores():
    students = {
        "Иванов": [("математика", 80), ("литература", 76), ("химия", 100)],
        "Петров": [("математика", 80), ("литература", 78)],
    }

    assert CalcRating(students).calc() == pytest.approx(
        {"Иванов": 256 / 3, "Петров": 79}
    )


def test_calc_omits_students_without_scores():
    assert CalcRating({"Иванов": []}).calc() == {}
