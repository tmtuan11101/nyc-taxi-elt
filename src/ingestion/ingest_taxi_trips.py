import os
import requests
from src.ingestion.s3_client import get_s3_client, ensure_bucket_exists


def ingest_taxi_data(year: int,month: int):
    taxi_trip_url = f"https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_{year}-{month:02d}.parquet"
    s3_destination = f"raw/taxi_trip_data/yellow_tripdata_{year}-{month:02d}.parquet"

    bucket = os.getenv("MINIO_BUCKET","nyc-taxi-bronze")
    s3 = get_s3_client()
    ensure_bucket_exists(s3,bucket)
    
    with requests.get(taxi_trip_url,stream=True,timeout=60) as respond:
        respond.raise_for_status()
        s3.upload_fileobj(respond.raw,bucket,s3_destination)

    print(f"uploaded data for month {month:02d} and year {year}")
    
def main():
    ingest_taxi_data(year=2024, month=1)

if __name__ == "__main__":
    main()

