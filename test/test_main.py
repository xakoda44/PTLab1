import pytest

from TextDataReader import TextDataReader
from XMLDataReader import XMLDataReader
from main import get_path_from_arguments, get_reader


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
