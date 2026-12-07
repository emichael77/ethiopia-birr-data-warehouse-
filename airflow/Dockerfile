# Start from the official Airflow image (Airflow already installed inside)
FROM apache/airflow:3.3.2

# Make a separate Python environment for OUR pipeline,
# so our packages never clash with Airflow's own packages
RUN python -m venv /home/airflow/pipeline_venv \
 && /home/airflow/pipeline_venv/bin/pip install --no-cache-dir \
      requests pandas sqlalchemy python-dotenv psycopg2-binary dbt-postgres