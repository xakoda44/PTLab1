import argparse
import sys

from CalcRating import CalcRating
from TextDataReader import TextDataReader


def get_path_from_arguments(args: list[str]) -> str:
    parser = argparse.ArgumentParser(description="Рейтинг студентов")
    parser.add_argument("-p", required=True, help="Путь к файлу с оценками")
    return parser.parse_args(args).p


def main() -> None:
    path = get_path_from_arguments(sys.argv[1:])
    try:
        students = TextDataReader().read(path)
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error

    rating = CalcRating(students).calc()
    print("Рейтинг студентов:")
    for name, average in rating.items():
        print(f"  {name}: {average:.2f}")


if __name__ == "__main__":
    main()
