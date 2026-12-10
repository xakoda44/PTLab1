import pytest

from CalcFirstQuartile import CalcFirstQuartile


def test_interpolates_boundary_and_excludes_higher_ratings():
    quartile = CalcFirstQuartile(
        {"Петров": 90.0, "Иванов": 60.0, "Орлова": 100.0, "Миронов": 80.0}
    )

    assert quartile.threshold() == pytest.approx(75.0)
    assert quartile.calc() == {"Иванов": 60.0}


def test_includes_every_student_on_boundary_and_orders_by_score():
    quartile = CalcFirstQuartile(
        {"Б": 70.0, "В": 70.0, "А": 70.0, "Г": 60.0, "Д": 95.0}
    )

    assert quartile.threshold() == pytest.approx(70.0)
    assert list(quartile.calc().items()) == [
        ("Г", 60.0), ("А", 70.0), ("Б", 70.0), ("В", 70.0)
    ]


def test_all_equal_ratings_are_included():
    ratings = {"А": 70.0, "Б": 70.0, "В": 70.0}
    quartile = CalcFirstQuartile(ratings)

    assert quartile.threshold() == pytest.approx(70.0)
    assert quartile.calc() == ratings


def test_one_student_is_included():
    ratings = {"А": 72.0}
    quartile = CalcFirstQuartile(ratings)

    assert quartile.threshold() == pytest.approx(72.0)
    assert quartile.calc() == ratings


def test_empty_rating_has_no_boundary_or_members():
    quartile = CalcFirstQuartile({})

    assert quartile.threshold() is None
    assert quartile.calc() == {}
