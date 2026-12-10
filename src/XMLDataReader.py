from xml.etree import ElementTree

from DataReader import DataReader
from Types import DataType


class XMLDataReader(DataReader):
    def read(self, path: str) -> DataType:
        try:
            root = ElementTree.parse(path).getroot()
        except ElementTree.ParseError as error:
            raise ValueError(f"Некорректный XML: {error}") from error

        if root.tag != "students":
            raise ValueError("Ожидался корневой элемент <students>")

        students: DataType = {}
        for student in root:
            name = student.get("name", "").strip()
            if student.tag != "student" or not name:
                raise ValueError("Ожидался элемент <student> с атрибутом name")
            if name in students:
                raise ValueError(f"Повтор ФИО: {name}")
            students[name] = self._read_subjects(student)

        return students

    @staticmethod
    def _read_subjects(student: ElementTree.Element) -> list[tuple[str, int]]:
        subjects: dict[str, int] = {}
        for subject in student:
            name = subject.get("name", "").strip()
            if subject.tag != "subject" or not name or len(subject):
                raise ValueError(
                    "Ожидался элемент <subject> с именем и баллом"
                )
            if name in subjects:
                raise ValueError(f"Повтор предмета: {name}")
            try:
                score = int(subject.text or "")
            except ValueError as error:
                raise ValueError(
                    f"Балл по предмету «{name}» не целый"
                ) from error
            if not 0 <= score <= 100:
                raise ValueError(f"Балл по предмету «{name}» вне 0–100")
            subjects[name] = score

        return list(subjects.items())
