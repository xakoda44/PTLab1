import sys
from pathlib import Path

import pytest

from TextDataReader import TextDataReader
from XMLDataReader import XMLDataReader
from main import get_path_from_arguments, get_reader, main


def test_get_path_from_arguments():
    assert get_path_from_arguments(["-p", "data/data.txt"]) == "data/data.txt"


def test_get_path_requires_option():
    with pytest.raises(SystemExit) as error:
        get_path_from_arguments(["data/data.txt"])

    assert error.value.code == 2


@pytest.mark.parametrize(
    ("path", "reader_type"),
    [("data.txt", TextDataReader), ("data.XML", XMLDataReader)],
)
def test_selects_reader_by_extension(path, reader_type):
    assert isinstance(get_reader(path), reader_type)


def test_rejects_unsupported_extension():
    with pytest.raises(ValueError, match="Поддерживаемые форматы"):
        get_reader("data.csv")


@pytest.mark.parametrize("filename", ["data.txt", "data.xml"])
def test_main_prints_ratings_and_first_quartile(monkeypatch, capsys, filename):
    data = Path(__file__).resolve().parents[1] / "data" / filename
    monkeypatch.setattr(sys, "argv", ["main.py", "-p", str(data)])

    main()

    ratings, quartile = capsys.readouterr().out.split(
        "Студенты первого квартиля (Q1):\n"
    )
    assert "Иванов Иван Иванович: 82.00" in ratings
    assert "Петров Пётр Петрович: 83.67" in ratings
    assert "Сидорова Анна Олеговна: 93.00" in ratings
    assert "Орлова Мария Сергеевна: 70.00" in ratings
    assert quartile == "  Орлова Мария Сергеевна: 70.00\n"


def test_main_prints_message_for_empty_data(monkeypatch, capsys, tmp_path):
    path = tmp_path / "empty.xml"
    path.write_text("<students/>", encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["main.py", "-p", str(path)])

    main()

    assert "Нет студентов с оценками." in capsys.readouterr().out


def test_main_reports_bad_input(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["main.py", "-p", "data.csv"])

    with pytest.raises(SystemExit, match="Поддерживаемые форматы"):
        main()
