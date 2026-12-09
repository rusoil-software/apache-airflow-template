"""Создание аналитических признаков."""

def transform_data(clean_path: str, config: dict) -> str:
    """
    TODO для студента:
    Добавить признаки:
    - trip_duration_minutes
    - pickup_hour
    - pickup_day
    - average_speed_mph

    Использовать total_amount из исходного набора как готовое поле.
    Защититься от деления на ноль и некорректных временных отметок.
    Сохранить результат в config['paths']['transformed_file'].
    Вернуть путь к файлу.
    """
    raise NotImplementedError("Реализуйте transform_data()")
