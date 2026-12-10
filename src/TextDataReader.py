from DataReader import DataReader
from Types import DataType


class TextDataReader(DataReader):
    def read(self, path: str) -> DataType:
        students: DataType = {}
        name = None
        with open(path, encoding="utf-8") as file:
            for number, line in enumerate(file, start=1):
                content = line.strip()
                if not content:
                    continue
                if not line[0].isspace():
                    name = content
                    if name in students:
                        raise ValueError(f"Строка {number}: повтор ФИО {name}")
                    students[name] = []
                    continue

                subject, separator, score = content.partition(":")
                if name is None or not separator or not subject.strip():
                    raise ValueError(f"Строка {number}: ожидался предмет")
                students[name].append((subject.strip(), int(score)))

        return students
