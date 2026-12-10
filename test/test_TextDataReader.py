import pytest

from TextDataReader import TextDataReader


def test_read_parses_students_and_subjects(tmp_path):
    path = tmp_path / "students.txt"
    path.write_text(
        "\nИванов Иван\n    русский язык:91\n    химия:100\n"
        "\nПетров Пётр\n    литература:78\n",
        encoding="utf-8",
    )

    assert TextDataReader().read(path) == {
        "Иванов Иван": [("русский язык", 91), ("химия", 100)],
        "Петров Пётр": [("литература", 78)],
    }


@pytest.mark.parametrize("text", ["    химия:50", "Иванов\n    химия 50"])
def test_read_rejects_misplaced_or_malformed_subject(tmp_path, text):
    path = tmp_path / "students.txt"
    path.write_text(text, encoding="utf-8")

    with pytest.raises(ValueError, match="ожидался предмет"):
        TextDataReader().read(path)
