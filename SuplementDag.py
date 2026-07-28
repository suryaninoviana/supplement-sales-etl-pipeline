import datetime as dt
from datetime import timedelta

from airflow import DAG
from airflow.operators.bash_operator import BashOperator
from airflow.operators.python_operator import PythonOperator


default_args = {
    'owner': 'yana',
    'start_date': dt.datetime(2024, 1, 1),
    'retries': 1,
    'retry_delay': dt.timedelta(minutes=5),
}


with DAG('etl_sales_sabtu',
         default_args=default_args,
         schedule_interval='10,20,30 9 * * 6',
         catchup=False,
         ) as dag:

    python_extract1 = BashOperator(task_id='python_extract', bash_command='sudo -u airflow python /opt/airflow/scripts/extract1.py')
    python_transform1 = BashOperator(task_id='python_transform', bash_command='sudo -u airflow python /opt/airflow/scripts/transform1.py')
    python_load1 = BashOperator(task_id='python_load', bash_command='sudo -u airflow python /opt/airflow/scripts/load1.py')
    

python_extract1 >> python_transform1 >> python_load1