README

Коротко о проекте
-----------------
Небольшой CLI-инструмент для генерации отчётов по CSV с данными по странам. Текущий встроенный отчёт —
`average-gdp` (средний ВВП по странам, объединён по всем переданным файлам).

Быстрое начало
--------------
1) Создайте и активируйте виртуальное окружение:

```bash
python -m venv .venv
source .venv/bin/activate
```

2) Установите зависимости:

```bash
pip install -r requirements.txt
```

3) Запустите пример:

```bash
python -m src.cli --files data/economic1.csv data/economic2.csv --report average-gdp
```

Примеры запуска
---------------
Скриншот запуска отчёта `average-gdp` (пример вывода в терминале):

![Запуск average-gdp](examples/run_average_gdp.png)

Скриншот прогона тестов (pytest):

![Прогон тестов](examples/run_tests.png)


```
|   # | Country        |   Average Gdp |
|   1 | United States  |      23923.67 |
|   2 | China          |      17810.33 |
|   3 | Japan          |       4467.00 |
```


Короткое описание
------------------
- `--files` — список CSV-файлов для обработки
- `--report` — имя отчёта (напр., `average-gdp`)
- Вывод — таблица в консоль, с нумерацией и округлёнными числами

Как добавить свой отчёт
----------------------
1. Создайте файл в `reports/`, например `reports/my_report.py`.
2. Реализуйте функцию `generate(files)` и зарегистрируйте её:

```python
from .registry import register

@register("my-report")
def generate(files):
    # files — список путей к CSV
    return [{"country": "X", "my_metric": 123}]
```

Тесты
-----
Запуск тестов:

```bash
pytest -q
```

Выходные коды
-------------
- `0` — успех
- `2` — отчёт не найден
- `3` — ошибка при выполнении отчёта
- `4` — один или несколько файлов не найдены

