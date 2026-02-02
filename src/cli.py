from tabulate import tabulate
import argparse
import os
import pkgutil
import importlib
import sys


def discover_reports():
    try:
        pkg = importlib.import_module("reports")
    except Exception:
        return

    if not hasattr(pkg, "__path__"):
        return

    for _finder, name, _ispkg in pkgutil.iter_modules(pkg.__path__):
        try:
            importlib.import_module("reports." + name)
        except Exception:
            # если модуль отчёта сломан, пропускаем его
            pass


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--files", "-f", nargs="+", required=True, help="CSV файлы с данными")
    parser.add_argument("--report", "-r", required=True, help="Имя отчёта для генерации")
    args = parser.parse_args(argv)

    missing = [p for p in args.files if not os.path.exists(p)]
    if missing:
        print("Не найдены следующие файлы:")
        for p in missing:
            print(" -", p)
        return 4

    discover_reports()

    from reports import get_report, available_reports

    report = get_report(args.report)
    if not report:
        print("Неизвестный отчёт:", args.report)
        print("Доступные отчёты:", ", ".join(available_reports()))
        return 2

    try:
        rows = report(args.files)
    except Exception as e:
        print("Ошибка при выполнении отчёта:", e, file=sys.stderr)
        return 3

    if not rows:
        print("Нет данных")
        return 0

    # Построить простую таблицу для вывода
    headers = ["#"]
    for k in rows[0].keys():
        headers.append(k.replace("_", " ").title())

    table = []
    for idx, r in enumerate(rows, start=1):
        row = [idx]
        for v in r.values():
            row.append(v)
        table.append(row)

    print(tabulate(table, headers=headers, floatfmt=".2f", tablefmt="github"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
