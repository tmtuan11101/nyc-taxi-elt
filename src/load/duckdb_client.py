import duckdb
import os
from dotenv import load_dotenv

def get_duckdb_connection():
    load_dotenv()
    con = duckdb.connect()
    con.execute("INSTALL httpfs")
    con.execute("LOAD httpfs")
    con.execute("SET s3_endpoint = 'localhost:9000'")
    con.execute("SET s3_use_ssl = false")
    con.execute("SET s3_url_style = 'path'")
    minio_user = os.getenv("MINIO_ROOT_USER")
    minio_pass = os.getenv("MINIO_ROOT_PASSWORD") 
    con.execute(f"SET s3_access_key_id = '{minio_user}'")
    con.execute(f"SET s3_secret_access_key = '{minio_pass}'")
    con.execute("INSTALL POSTGRES")
    con.execute("LOAD POSTGRES")
    post_user = os.getenv("POSTGRES_USER")
    post_pass = os.getenv("POSTGRES_PASSWORD")
    post_db = os.getenv("POSTGRES_DB")
    con.execute(f"ATTACH 'dbname={post_db} user={post_user} password={post_pass} host=localhost port=5432' AS pg(TYPE POSTGRES)")
    con.execute("CREATE SCHEMA IF NOT EXISTS pg.raw")
    return con

def main():
    my_db = get_duckdb_connection()         
    print(my_db.execute("SELECT schema_name FROM duckdb_schemas() WHERE database_name = 'pg'").fetchall())

if __name__ == "__main__":
    main()