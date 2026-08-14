from __future__ import annotations
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {"owner": "data-quality", "retries": 2, "retry_delay": timedelta(minutes=2)}

with DAG(
    dag_id="data_quality_checks",
    start_date=datetime(2026, 1, 1),
    schedule="0 */6 * * *",
    catchup=False,
    default_args=default_args,
    tags=["swiftroute", "quality"],
) as dag:
    dbt_tests = BashOperator(task_id="dbt_tests", bash_command="cd /opt/airflow/project/dbt && dbt test --profiles-dir .")
    custom_checks = BashOperator(task_id="custom_quality_checks", bash_command="cd /opt/airflow/project && python -m src.quality_checks")

    dbt_tests >> custom_checks

