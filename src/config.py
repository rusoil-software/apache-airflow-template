"""Загрузка конфигурации проекта."""

from pathlib import Path
import yaml

DEFAULT_CONFIG_PATH = Path("/opt/airflow/config/config.yaml")


def load_config(path: str | Path = DEFAULT_CONFIG_PATH) -> dict:
    """Прочитать YAML-конфигурацию и вернуть словарь параметров."""
    config_path = Path(path)
    if not config_path.exists():
        raise FileNotFoundError(f"Configuration file not found: {config_path}")

    with config_path.open("r", encoding="utf-8") as stream:
        config = yaml.safe_load(stream)

    if not isinstance(config, dict):
        raise ValueError("Configuration root must be a YAML mapping.")

    return config
