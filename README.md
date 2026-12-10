# Лабораторная работа № 1. Git и GitHub Actions

Программа читает оценки студентов из текстового файла и рассчитывает средний
балл каждого студента. GitHub Actions запускает проверку стиля и тесты при
публикации изменений в ветке `main`.

```bash
python -m pip install -r requirements.txt
python -m pycodestyle src test
python -m pytest
python src/main.py -p data/data.txt
```
