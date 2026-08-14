from __future__ import annotations
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {"owner": "analytics", "retries": 2, "retry_delay": timedelta(minutes=2)}

with DAG(
    dag_id="daily_kpi_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args=default_args,
    tags=["swiftroute", "kpi"],
) as dag:
    run_dbt = BashOperator(task_id="refresh_analytics_models", bash_command="cd /opt/airflow/project/dbt && dbt build --profiles-dir .")
    calculate_kpis = BashOperator(task_id="calculate_daily_kpis", bash_command="cd /opt/airflow/project && python -m src.jobs.daily_kpis")

    run_dbt >> calculate_kpis

