# NYC yellow taxi basic end-to-end ELT pipeline 
This project aim to create a basic end-to-end elt pipeline that ingest data from NYC trip record data and open-meteo API using free non-commercial tool like Silo for data lake, postgres for rdbms, apache airflow for workflow management.

## Architecture 
Data source -> Python ingestion ->  Silo (Bronze) -> DuckDB -> PostgreSQL -> dbt -> Airflow -> Metabase

