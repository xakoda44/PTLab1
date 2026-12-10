import pytest

from XMLDataReader import XMLDataReader


def test_read_parses_names_and_boundary_scores(tmp_path):
    path = tmp_path / "students.xml"
    path.write_text(
        '<students><student name="Анна Петрова">'
        '<subject name="русский язык"> 100 </subject>'
        '<subject name=" химия ">0</subject>'
        '</student><student name="Иван Иванов"/>'
        '</students>',
        encoding="utf-8",
    )

    assert XMLDataReader().read(path) == {
        "Анна Петрова": [("русский язык", 100), ("химия", 0)],
        "Иван Иванов": [],
    }


def test_empty_collection_and_repeated_reads(tmp_path):
    path = tmp_path / "students.xml"
    reader = XMLDataReader()
    path.write_text('<students><student name="Иванов"/></students>')
    assert reader.read(path) == {"Иванов": []}

    path.write_text("<students/>")
    assert reader.read(path) == {}


@pytest.mark.parametrize(
    ("xml", "message"),
    [
        ("<students>", "Некорректный XML"),
        ("<root/>", "корневой элемент"),
        ('<students><other name="A"/></students>', "элемент <student>"),
        ("<students><student/></students>", "атрибутом name"),
        (
            '<students><student name="A"/><student name="A"/></students>',
            "Повтор ФИО",
        ),
        ('<students><student name="A"><subject/></student></students>',
         "элемент <subject>"),
        ('<students><student name="A"><other name="X">70</other>'
         '</student></students>', "элемент <subject>"),
        ('<students><student name="A"><subject name="X"><score>70</score>'
         '</subject></student></students>', "элемент <subject>"),
        (
            '<students><student name="A"><subject name="X">1</subject>'
            '<subject name="X">2</subject></student></students>',
            "Повтор предмета",
        ),
    ],
)
def test_read_rejects_bad_structure(tmp_path, xml, message):
    path = tmp_path / "students.xml"
    path.write_text(xml, encoding="utf-8")

    with pytest.raises(ValueError, match=message):
        XMLDataReader().read(path)


@pytest.mark.parametrize(
    ("score", "message"),
    [("", "не целый"), ("91.5", "не целый"),
     ("-1", "вне"), ("101", "вне")],
)
def test_read_rejects_bad_scores(tmp_path, score, message):
    path = tmp_path / "students.xml"
    path.write_text(
        '<students><student name="A">'
        f'<subject name="X">{score}</subject>'
        '</student></students>',
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match=message):
        XMLDataReader().read(path)


def test_read_propagates_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        XMLDataReader().read(tmp_path / "missing.xml")
