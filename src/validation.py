"""Контроль качества преобразованных данных."""

def validate_data(transformed_path: str, config: dict) -> str:
    """
    TODO для студента:
    1. Проверить дубликаты, обязательные пропуски, типы и диапазоны.
    2. Разделить критические проверки и предупреждения.
    3. Сформировать JSON-отчёт с результатами каждой проверки.
    4. При нарушении критического правила выбросить исключение.
    5. Вернуть путь к JSON-отчёту.

    Рекомендуемая структура отчёта:
    {
      "dataset": "...",
      "rows_checked": 123,
      "checks": [{"name": "...", "status": "passed", "details": "..."}],
      "critical_failures": 0,
      "warnings": 0,
      "overall_status": "passed"
    }
    """
    raise NotImplementedError("Реализуйте validate_data()")
