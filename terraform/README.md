# Terraform Infrastructure

Manages all AWS resources for the MLOps pipeline.

## Resources

| Resource | Name | Purpose |
|---|---|---|
| S3 bucket | mlops-iris-artifacts-{account_id} | Stores model artifact (.tar.gz) |
| IAM role | mlops-iris-sagemaker-role | Grants SageMaker access to S3 and CloudWatch |
| SageMaker model | mlops-iris-model | References container image and model artifact |
| SageMaker endpoint config | mlops-iris-endpoint-config | Defines serverless settings (2048 MB, max 5 concurrent) |
| SageMaker endpoint | mlops-iris-endpoint | Live prediction endpoint |
| SNS topic | mlops-iris-alerts | Notification channel for CloudWatch alarms |
| CloudWatch alarm | mlops-iris-invocation-errors | Fires on any 5XX error from the endpoint |
| CloudWatch dashboard | mlops-iris-dashboard | Shows Invocations, 5XX Errors, and Model Latency |

SageMaker, SNS, and CloudWatch resources are only created when `model_data_url` is provided.

## Usage

### Apply base infra (S3 + IAM only)
```bash
terraform init
terraform apply
```

### Deploy with model
```bash
terraform apply -var="model_data_url=s3://mlops-iris-artifacts-{account_id}/model.tar.gz"
```

### Tear down all resources
```bash
terraform destroy -var="model_data_url=s3://mlops-iris-artifacts-{account_id}/model.tar.gz"
```

Always run destroy at the end of each session to avoid idle charges.

## Variables

| Variable | Default | Description |
|---|---|---|
| aws_region | us-east-1 | AWS region |
| project_name | mlops-iris | Prefix for all resource names |
| model_data_url | "" | S3 URI of model artifact - leave empty to skip SageMaker resources |
| sagemaker_image_uri | sklearn 1.2-1 | ECR image for inference container |
| alert_email | ulyssedelepoulle@gmail.com | Email address for CloudWatch alarm notifications |
