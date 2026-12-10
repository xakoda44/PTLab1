# Лабораторная работа № 1. Git и GitHub Actions

[![Testing the Python code](https://github.com/xakoda44/PTLab1/workflows/Testing%20the%20Python%20code/badge.svg)](https://github.com/xakoda44/PTLab1/actions/workflows/github-actions-testing.yml)

**Дисциплина:** Технологии программирования

**Вариант:** 5

## Постановка задачи

Программа читает оценки студентов, рассчитывает их средние баллы и выводит
студентов из первого квартиля распределения по рейтингу. Базовый формат
входных данных — TXT, индивидуальный — XML. При изменениях в `main`
GitHub Actions автоматически проверяет стиль кода и запускает тесты.

## Запуск

В корне репозитория в окружении с Python 3.10 выполните:

```bash
python -m pip install -r requirements.txt
python src/main.py -p data/data.txt
python src/main.py -p data/data.xml
```

Команды проверки:

```bash
python -m pycodestyle src test
python -m pytest
```

Проект использует Python 3.10, стандартную библиотеку
(`argparse`, `abc`, `statistics`, `xml.etree.ElementTree`), pytest,
pycodestyle, Git и GitHub Actions. Лицензия проекта — [MIT](LICENSE).

## Формат данных и расчёт

В [TXT](data/data.txt) ФИО начинается с новой строки. Ниже с отступом идут
строки в формате `предмет:балл`. В [XML](data/data.xml) ФИО и названия
предметов передаются в атрибутах `name`, поэтому могут содержать пробелы.
Балл в XML должен быть целым числом от 0 до 100.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<students>
  <student name="Иванов Иван Иванович">
    <subject name="математика">80</subject>
    <subject name="русский язык">90</subject>
  </student>
</students>
```

Рейтинг студента — среднее арифметическое его оценок. Если оценок нет,
студент не входит в распределение. Верхняя граница первого квартиля
определяется как 25-й процентиль с линейной интерполяцией. Для
отсортированного ряда из `n` оценок он соответствует позиции
`0.25 × (n − 1)` при индексации с нуля. В выборку входят все студенты
с рейтингом не выше границы, включая совпадения. Единственный рейтинг
считается границей, а при пустом наборе программа выводит сообщение.

На демонстрационных данных отсортированные рейтинги равны 70, 82,
83,67 и 93. Граница Q1 равна `70 + 0.75 × (82 − 70) = 79`. В первый
квартиль попадает Орлова Мария Сергеевна со средним баллом 70.

## UML-диаграмма классов

```mermaid
classDiagram
    direction LR
    class DataReader {
        <<abstract>>
        +read(path) DataType*
    }
    class TextDataReader {
        +read(path) DataType
    }
    class XMLDataReader {
        +read(path) DataType
        -_read_subjects(student)
    }
    class CalcRating {
        +data DataType
        +calc() RatingType
    }
    class CalcFirstQuartile {
        +rating RatingType
        +threshold() Optional~float~
        +calc() RatingType
    }
    class main {
        <<module>>
        +get_path_from_arguments(args) str
        +get_reader(path) DataReader
        +main()
    }

    DataReader <|-- TextDataReader
    DataReader <|-- XMLDataReader
    main ..> DataReader : читает оценки
    main ..> CalcRating : считает средние
    main ..> CalcFirstQuartile : отбирает студентов
```

## История Git и проверка CI

Workflow [Testing the Python code](.github/workflows/github-actions-testing.yml)
на GitHub Actions выполняет те же команды проверки на Python 3.10.
Для эксперимента использованы три последовательных коммита в `main`.

| Коммит | Изменение | Результат GitHub Actions |
| --- | --- | --- |
| `11cdb21` | Базовая программа и workflow | [7 тестов прошли](https://github.com/xakoda44/PTLab1/actions/runs/48616667164) |
| `1103dee` | В знаменатель формулы среднего добавлена единица | [1 тест упал, 6 прошли](https://github.com/xakoda44/PTLab1/actions/runs/48616758259) |
| `9de9c72` | Восстановлена формула среднего | [7 тестов прошли](https://github.com/xakoda44/PTLab1/actions/runs/48616860442) |

XML-читатель и его тесты разработаны в ветке `feature/xml-reader`.
Расчёт первого квартиля и его тесты добавлены в `feature/first-quartile`.
Обе ветки проверены и объединены с `main` отдельными merge-коммитами.

## Выводы

Интерфейс `DataReader` позволил добавить XML-формат, сохранив работу
TXT-читателя и общий расчёт среднего балла. Тесты проверяют обработку
повреждённого XML, граничные баллы и совпадения на границе Q1.
В итоговой версии 35 тестов проходят, а покрытие строк составляет 98%.

Контрольная ошибка прошла проверку стиля, но изменила средний балл с
85,33 до 64 в тестовом наборе. Тест расчёта обнаружил это изменение.
Workflow запускает обе проверки на каждом push в `main` и при pull
request в эту ветку.
