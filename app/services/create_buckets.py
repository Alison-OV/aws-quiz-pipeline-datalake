from app.services.aws_clients import s3


buckets = [
    "raw",
    "bronze",
    "silver",
    "gold"
]

for bucket in buckets:
    s3.create_bucket(Bucket=bucket)
    print(f"Bucket created: {bucket}")