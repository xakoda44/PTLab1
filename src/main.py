import argparse
import sys
from pathlib import Path

from CalcFirstQuartile import CalcFirstQuartile
from CalcRating import CalcRating
from DataReader import DataReader
from TextDataReader import TextDataReader
from XMLDataReader import XMLDataReader


def get_path_from_arguments(args: list[str]) -> str:
    parser = argparse.ArgumentParser(description="Рейтинг студентов")
    parser.add_argument("-p", required=True, help="Путь к файлу с оценками")
    return parser.parse_args(args).p


def get_reader(path: str) -> DataReader:
    extension = Path(path).suffix.lower()
    if extension == ".txt":
        return TextDataReader()
    if extension == ".xml":
        return XMLDataReader()
    raise ValueError("Поддерживаемые форматы: .txt и .xml")


def main() -> None:
    path = get_path_from_arguments(sys.argv[1:])
    try:
        students = get_reader(path).read(path)
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error

    rating = CalcRating(students).calc()
    print("Рейтинг студентов:")
    for name, average in rating.items():
        print(f"  {name}: {average:.2f}")

    quartile = CalcFirstQuartile(rating).calc()
    print("Студенты первого квартиля (Q1):")
    if not quartile:
        print("Нет студентов с оценками.")
    for name, average in quartile.items():
        print(f"  {name}: {average:.2f}")


if __name__ == "__main__":
    main()
