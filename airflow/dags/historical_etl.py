from __future__ import annotations
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {"owner": "data-engineering", "retries": 2, "retry_delay": timedelta(minutes=2)}

with DAG(
    dag_id="historical_etl",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    default_args=default_args,
    tags=["swiftroute"],
) as dag:
    generate_data = BashOperator(task_id="generate_data", bash_command="cd /opt/airflow/project && python -m src.data_generator.batch --days 90 --load")
    run_dbt_staging = BashOperator(task_id="run_dbt_staging", bash_command="cd /opt/airflow/project/dbt && dbt run --select staging intermediate --profiles-dir .")
    run_dbt_marts = BashOperator(task_id="run_dbt_marts", bash_command="cd /opt/airflow/project/dbt && dbt run --select marts --profiles-dir .")
    run_quality_checks = BashOperator(task_id="run_quality_checks", bash_command="cd /opt/airflow/project/dbt && dbt test --profiles-dir . && python -m src.quality_checks")

    generate_data >> run_dbt_staging >> run_dbt_marts >> run_quality_checks

