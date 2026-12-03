from src.load.duckdb_client import get_duckdb_connection

def main():
    data_con = get_duckdb_connection()
    data_con.execute("CREATE OR REPLACE TABLE pg.raw.taxi_zones AS SELECT * FROM read_csv_auto('s3://nyc-taxi-bronze/raw/taxi_zones/taxi_zone_lookup.csv')")
    print(data_con.execute("SELECT COUNT(*) FROM pg.raw.taxi_zones").fetchone())

if __name__ == "__main__":
    main()

