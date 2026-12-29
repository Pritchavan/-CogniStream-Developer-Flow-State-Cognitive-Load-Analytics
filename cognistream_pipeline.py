
from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "cognistream",
    "depends_on_past": False,
    "retries": 1,
}

with DAG(
    dag_id="cognistream_data_pipeline",
    default_args=default_args,
    description="CogniStream automated data processing pipeline",
    start_date=datetime(2026, 12, 1),
    schedule=None,
    catchup=False,
    tags=["cognistream", "data-analytics"],
) as dag:

    generate_dataset = BashOperator(
        task_id="generate_dataset",
        bash_command="python /opt/airflow/scripts/generate_dataset.py",
    )

    validate_dataset = BashOperator(
        task_id="validate_dataset",
        bash_command="python /opt/airflow/scripts/validate_dataset.py",
    )

    clean_dataset = BashOperator(
        task_id="clean_dataset",
        bash_command="python /opt/airflow/scripts/data_cleaning.py",
    )

    polars_processing = BashOperator(
        task_id="polars_processing",
        bash_command="python /opt/airflow/scripts/polars_processing.py",
    )

    generate_dataset >> validate_dataset >> clean_dataset >> polars_processing
