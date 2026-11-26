import os
import requests
from src.ingestion.s3_client import get_s3_client, ensure_bucket_exists

taxi_zone_url = "https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv"
S3_destination = "raw/taxi_zones/taxi_zone_lookup.csv"

def main():
    bucket = os.getenv("MINIO_BUCKET","nyc-taxi-bronze")
    s3 = get_s3_client()
    ensure_bucket_exists(s3,bucket)
    
    respond = requests.get(taxi_zone_url,timeout=30)
    respond.raise_for_status()

    s3.put_object(
        Bucket = bucket,
        Key = S3_destination,
        Body = respond.content,
        ContentType="text/csv",
    )
    print("done")

if __name__ == "__main__":
    main()