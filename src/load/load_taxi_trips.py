from src.load.duckdb_client import get_duckdb_connection

def main(year:int,month:int):
    data_con = get_duckdb_connection()
    data_con.execute(f"CREATE OR REPLACE TABLE pg.raw.yellow_taxi_trips AS SELECT * FROM read_parquet('s3://nyc-taxi-bronze/raw/taxi_trip_data/yellow_tripdata_{year}-{month:02d}.parquet')")
    print(data_con.execute("SELECT COUNT(*) FROM pg.raw.yellow_taxi_trips").fetchone())

if __name__== "__main__":
    main(2024,1)

