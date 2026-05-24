import os
import sys

# PARCHE: Evita el error "Could not determine home directory" en entornos restringidos
if sys.platform == "win32":
    if not os.environ.get("USERPROFILE"):
        os.environ["USERPROFILE"] = os.getcwd()
    if not os.environ.get("HOMEDRIVE"):
        os.environ["HOMEDRIVE"] = os.path.splitdrive(os.getcwd())[0]
    if not os.environ.get("HOMEPATH"):
        os.environ["HOMEPATH"] = os.path.splitdrive(os.getcwd())[1]
else:
    if not os.environ.get("HOME"):
        os.environ["HOME"] = os.getcwd()

# Ahora sí, tus imports y clientes normales
import boto3

AWS_ENDPOINT = "http://localhost:4566"

sqs = boto3.client(
    "sqs",
    endpoint_url=AWS_ENDPOINT,
    region_name="us-east-1",
    aws_access_key_id="test",
    aws_secret_access_key="test"
)

s3 = boto3.client(
    "s3",
    endpoint_url=AWS_ENDPOINT,
    region_name="us-east-1",
    aws_access_key_id="test",
    aws_secret_access_key="test"
)