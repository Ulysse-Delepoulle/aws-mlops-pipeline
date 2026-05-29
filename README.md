# AWS MLOps Pipeline

End-to-end MLOps pipeline deploying a scikit-learn model to AWS SageMaker Serverless Inference. Built to learn MLOps fundamentals: infrastructure as code with Terraform, CI/CD with GitHub Actions, model deployment workflows, and AWS cost management. The model (RandomForestClassifier on Iris) is intentionally simple - the focus is the pipeline, not the model.

## Tech Stack

- Python 3.11 / scikit-learn 1.2.2
- AWS SageMaker Serverless Inference
- AWS S3, IAM, CloudWatch, SNS
- Terraform
- GitHub Actions
- pytest

## Setup

### Prerequisites

- AWS account with credits configured (`aws configure`)
- [AWS CLI](https://aws.amazon.com/cli/)
- [Terraform](https://developer.hashicorp.com/terraform/install)
- Python 3.11

### Run locally (Phase 1)

```bash
py -3.11 -m venv .venv
source .venv/Scripts/activate   # Windows Git Bash
pip install -r requirements.txt
pytest tests/ -v
```

### Provision infrastructure (Phase 2)

```bash
cd terraform
terraform init
terraform apply
```

### Train, deploy, invoke (Phase 3)

```bash
# Train and validate
python -m src.train
python -m src.validate

# Package model artifact
python scripts/package_model.py

# Upload to S3 (get bucket name from terraform output)
BUCKET=$(cd terraform && terraform output -raw s3_bucket_name)
aws s3 cp model.tar.gz s3://$BUCKET/model.tar.gz

# Deploy endpoint
cd terraform
terraform apply -var="model_data_url=s3://$BUCKET/model.tar.gz"

# Invoke
python scripts/invoke_endpoint.py
```

Terraform also provisions a CloudWatch dashboard (Invocations, 5XX Errors, Model Latency) and an alarm that emails on any 5XX error.

### CI/CD with GitHub Actions (Phase 4)

Every push to `main` automatically runs the full pipeline: tests, training, validation, packaging, S3 upload, and endpoint deployment.

One-time setup:

1. Add two GitHub Secrets in your repo settings (`Settings > Secrets > Actions`):
   - `AWS_ACCESS_KEY_ID`
   - `AWS_SECRET_ACCESS_KEY`

2. Create the Terraform state bucket:
   ```bash
   aws s3 mb s3://mlops-iris-tfstate-{account_id} --region us-east-1
   ```

3. Migrate local Terraform state to S3:
   ```bash
   cd terraform
   terraform init -migrate-state
   ```

After that, pushing to `main` triggers the pipeline automatically.

### Tear down

Always destroy resources after each session:

```bash
cd terraform
terraform destroy -var="model_data_url=s3://$BUCKET/model.tar.gz"
```

## Cost Considerations

- AWS Budget set at $60/month with CloudWatch alerts at $5, $20, and $50
- Uses SageMaker Serverless Inference only - pay per request, zero cost when idle
- Always run `terraform destroy` after testing to avoid orphaned resource charges
- Estimated total cost per session: < $0.10
- Never commit AWS credentials - use `aws configure` locally, GitHub Secrets for CI/CD
