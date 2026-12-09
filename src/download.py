"""Загрузка исходных данных NYC TLC."""

def download_data(config: dict) -> str:
    """
    TODO для студента:
    1. Получить URL и целевой путь из config.
    2. Скачать файл потоково через requests.
    3. Использовать timeout и raise_for_status().
    4. Записывать сначала во временный файл, затем атомарно переименовать.
    5. Не перезаписывать корректный файл без необходимости.
    6. Вернуть путь к загруженному файлу (str).

    Подсказка: requests.get(..., stream=True), pathlib.Path.
    """
    raise NotImplementedError("Реализуйте download_data()")
