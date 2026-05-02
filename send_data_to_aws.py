import boto3
import json
from datetime import datetime

bucket_name = "edge-demo-aws-minh"

s3 = boto3.client("s3")

data = {
    "device_id": "edge-node-demo-01",
    "temperature": 28.5,
    "humidity": 62,
    "status": "normal",
    "message": "Hello AWS from Python",
    "timestamp": datetime.now().isoformat()
}

file_name = "edge_data.json"

s3.put_object(
    Bucket=bucket_name,
    Key=file_name,
    Body=json.dumps(data),
    ContentType="application/json"
)

print("Data sent to AWS S3 successfully!")
print(data)