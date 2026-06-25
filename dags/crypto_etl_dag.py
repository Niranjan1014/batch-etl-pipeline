"""
Crypto ETL DAG - Daily batch pipeline to load CoinGecko data into PostgreSQL.
"""
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator

from etl.extract.coingecko_api import extract_coins
from etl.transform.transformer import transform_coins
from etl.load.postgres_loader import load_to_warehouse

default_args = {
    "owner": "niranjan",
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
    "email_on_failure": True,
    "email": ["cniranjan1410@gmail.com"],
}

with DAG(
    dag_id="crypto_etl_dag",
    default_args=default_args,
    description="Daily ETL pipeline for CoinGecko cryptocurrency data",
    schedule_interval="0 1 * * *",
    start_date=datetime(2025, 1, 1),
    catchup=False,
    tags=["etl", "crypto", "data-engineering"],
) as dag:

    extract = PythonOperator(task_id="extract_coins", python_callable=extract_coins)
    transform = PythonOperator(task_id="transform_coins", python_callable=transform_coins)
    load = PythonOperator(task_id="load_to_warehouse", python_callable=load_to_warehouse)

    extract >> transform >> load
