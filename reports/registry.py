from typing import Callable, Dict

# Словарь для хранения зарегистрированных отчётов
# ключ: имя отчёта (str), значение: функция-генератор отчёта (Callable)
_REPORTS: Dict[str, Callable] = {}


def register(name: str):
    
    def _decorate(func: Callable):
        _REPORTS[name] = func
        return func

    return _decorate


def get_report(name: str):
    """Вернуть функцию отчёта по имени или None, если не найдена"""
    return _REPORTS.get(name)


def available_reports():
    """Вернуть отсортированный список доступных имён отчётов"""
    return sorted(_REPORTS.keys())
