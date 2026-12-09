"""Учебный DAG: оркестрация ETL для NYC TLC Yellow Taxi."""

from datetime import datetime, timedelta, timezone

from airflow.sdk import dag, task

from src.config import load_config
from src.download import download_data
from src.source_check import check_source
from src.cleaning import clean_data
from src.transformations import transform_data
from src.validation import validate_data
from src.aggregation import aggregate_data
from src.publish import save_results


DEFAULT_ARGS = {
    "owner": "big-data-students",
    "retries": 2,
    "retry_delay": timedelta(seconds=60),
    "execution_timeout": timedelta(minutes=30),
}


@dag(
    dag_id="nyc_taxi_etl_pipeline",
    description="Учебный ETL-конвейер для NYC TLC Yellow Taxi Trip Records",
    start_date=datetime(2024, 1, 1, tzinfo=timezone.utc),
    schedule=None,  # TODO: после параметризации периода настройте @monthly
    catchup=False,
    max_active_runs=1,
    default_args=DEFAULT_ARGS,
    tags=["big-data", "etl", "nyc-tlc", "student-lab"],
)
def nyc_taxi_etl_pipeline():

    @task
    def load_project_config() -> dict:
        return load_config()

    @task
    def download_data_task(config: dict) -> str:
        return download_data(config)

    @task
    def check_source_task(raw_path: str, config: dict) -> str:
        return check_source(raw_path, config)

    @task
    def clean_data_task(raw_path: str, config: dict) -> str:
        return clean_data(raw_path, config)

    @task
    def transform_data_task(clean_path: str, config: dict) -> str:
        return transform_data(clean_path, config)

    @task
    def validate_data_task(transformed_path: str, config: dict) -> str:
        return validate_data(transformed_path, config)

    @task
    def aggregate_data_task(
        transformed_path: str,
        quality_report_path: str,
        config: dict,
    ) -> list[str]:
        return aggregate_data(transformed_path, quality_report_path, config)

    @task
    def save_results_task(
        transformed_path: str,
        aggregate_paths: list[str],
        quality_report_path: str,
        config: dict,
    ) -> str:
        return save_results(
            transformed_path,
            aggregate_paths,
            quality_report_path,
            config,
        )

    config = load_project_config()
    raw_path = download_data_task(config)
    checked_path = check_source_task(raw_path, config)
    cleaned_path = clean_data_task(checked_path, config)
    transformed_path = transform_data_task(cleaned_path, config)
    quality_report_path = validate_data_task(transformed_path, config)
    aggregate_paths = aggregate_data_task(
        transformed_path,
        quality_report_path,
        config,
    )
    save_results_task(
        transformed_path,
        aggregate_paths,
        quality_report_path,
        config,
    )


nyc_taxi_etl_pipeline()
