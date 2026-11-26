import os
import requests
from src.ingestion.s3_client import get_s3_client, ensure_bucket_exists
import calendar

def ingest_weather(year:int,month:int):
    last_day = calendar.monthrange(year, month)[1]
    start_date = f"{year}-{month:02d}-01"
    end_date = f"{year}-{month:02d}-{last_day:02d}"


    s3_destination = f"raw/weather/year={year}/month={month:02d}/nyc_weather_{year}-{month:02d}.json"

    bucket = os.getenv("MINIO_BUCKET","nyc-taxi-bronze")
    s3 = get_s3_client()
    ensure_bucket_exists(s3,bucket)
    
    url = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        "latitude": 40.7143,
        "longitude": -74.006,
        "start_date": start_date,
        "end_date": end_date,
        "hourly": "temperature_2m,precipitation,rain,snowfall,wind_speed_10m",
        "timezone": "America/New_York",
        
    }
    respond = requests.get(url, params=params, timeout=30)
    respond.raise_for_status()
    s3.put_object(
            Bucket = bucket,
            Key = s3_destination,
            Body = respond.content,
            ContentType="application/json"
        )
    print("done")

def main():
    ingest_weather(year=2024,month=1)

if __name__ == "__main__":
    main()

