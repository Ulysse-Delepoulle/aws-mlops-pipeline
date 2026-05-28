import boto3
import json

ENDPOINT_NAME = "mlops-iris-endpoint"
REGION = "us-east-1"

sample = [[5.1, 3.5, 1.4, 0.2]]

runtime = boto3.client("sagemaker-runtime", region_name=REGION)

response = runtime.invoke_endpoint(
    EndpointName=ENDPOINT_NAME,
    ContentType="application/json",
    Body=json.dumps({"inputs": sample}),
)

result = json.loads(response["Body"].read())
print(f"Input:      {sample}")
print(f"Prediction: {result['predictions']} (0=setosa, 1=versicolor, 2=virginica)")
