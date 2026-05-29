import boto3
import json
import time

ENDPOINT_NAME = "mlops-iris-endpoint"
REGION = "us-east-1"

samples = [
    [5.1, 3.5, 1.4, 0.2],  # setosa
    [4.9, 3.0, 1.4, 0.2],  # setosa
    [6.4, 3.2, 4.5, 1.5],  # versicolor
    [6.9, 3.1, 4.9, 1.5],  # versicolor
    [6.3, 3.3, 6.0, 2.5],  # virginica
    [7.1, 3.0, 5.9, 2.1],  # virginica
]

LABELS = {0: "setosa", 1: "versicolor", 2: "virginica"}

runtime = boto3.client("sagemaker-runtime", region_name=REGION)

print(f"Sending {len(samples)} predictions to {ENDPOINT_NAME}...\n")

for i, sample in enumerate(samples):
    response = runtime.invoke_endpoint(
        EndpointName=ENDPOINT_NAME,
        ContentType="application/json",
        Body=json.dumps({"inputs": [sample]}),
    )
    result = json.loads(response["Body"].read())
    label = LABELS[result["predictions"][0]]
    print(f"[{i+1}] Input: {sample} -> {result['predictions'][0]} ({label})")
    time.sleep(0.5)

print("\nDone. Check your CloudWatch dashboard in ~1 minute to see the data.")
