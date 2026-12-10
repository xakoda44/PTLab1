import pytest

from main import get_path_from_arguments


def test_get_path_from_arguments():
    assert get_path_from_arguments(["-p", "data/data.txt"]) == "data/data.txt"


def test_get_path_requires_option():
    with pytest.raises(SystemExit) as error:
        get_path_from_arguments(["data/data.txt"])

    assert error.value.code == 2
