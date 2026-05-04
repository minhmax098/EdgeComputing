# Send Data to Amazon AWS Using Python

Python Program → JSON Data → Amazon S3 Bucket

1. Requirements

Before running the project, make sure you have:

An AWS account

Python installed

PyCharm installed

AWS CLI installed

An S3 bucket created

An IAM user with S3 permission

boto3 Python library installed

2. Install AWS CLI

3. Create an S3 Bucket

4. Create an IAM User and Access Key

5. Configure AWS CLI

6. Create a Python Project in PyCharm, Install boto3, Python Code

Explanation

This project sends sample edge computing data from a local Python program to Amazon AWS. The data is formatted as JSON and uploaded to an Amazon S3 bucket using the boto3 SDK.

This simulates how an edge device can send collected data to the cloud for storage and further processing.

Send data to MQTT Broker

Broker: broker.hivemq.com
Port: 1883
Topic: edge/demo/data