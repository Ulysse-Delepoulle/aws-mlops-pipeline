terraform {
  backend "s3" {
    bucket = "mlops-iris-tfstate-351090596757"
    key    = "terraform.tfstate"
    region = "us-east-1"
  }

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

data "aws_caller_identity" "current" {}

# ------------------------------------------------------------------
# S3 bucket - stores the trained model artifact (.tar.gz)
# ------------------------------------------------------------------
resource "aws_s3_bucket" "model_artifacts" {
  bucket        = "${var.project_name}-artifacts-${data.aws_caller_identity.current.account_id}"
  force_destroy = true
}

resource "aws_s3_bucket_versioning" "model_artifacts" {
  bucket = aws_s3_bucket.model_artifacts.id
  versioning_configuration {
    status = "Enabled"
  }
}

# ------------------------------------------------------------------
# IAM role - grants SageMaker permission to access S3 and CloudWatch
# ------------------------------------------------------------------
resource "aws_iam_role" "sagemaker_execution" {
  name = "${var.project_name}-sagemaker-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Action    = "sts:AssumeRole"
      Principal = { Service = "sagemaker.amazonaws.com" }
    }]
  })
}

resource "aws_iam_role_policy_attachment" "sagemaker_access" {
  role       = aws_iam_role.sagemaker_execution.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonSageMakerFullAccess"
}

resource "aws_iam_role_policy_attachment" "s3_access" {
  role       = aws_iam_role.sagemaker_execution.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonS3FullAccess"
}

# ------------------------------------------------------------------
# SageMaker resources - only created when model_data_url is provided
# (set in Phase 3 after uploading the model artifact to S3)
# ------------------------------------------------------------------
resource "aws_sagemaker_model" "iris" {
  count              = var.model_data_url != "" ? 1 : 0
  name               = "${var.project_name}-model"
  execution_role_arn = aws_iam_role.sagemaker_execution.arn

  primary_container {
    image          = var.sagemaker_image_uri
    model_data_url = var.model_data_url
    environment = {
      SAGEMAKER_PROGRAM          = "inference.py"
      SAGEMAKER_SUBMIT_DIRECTORY = "/opt/ml/model/code"
    }
  }
}

resource "aws_sagemaker_endpoint_configuration" "iris" {
  count = var.model_data_url != "" ? 1 : 0
  name  = "${var.project_name}-endpoint-config"

  production_variants {
    variant_name = "default"
    model_name   = aws_sagemaker_model.iris[0].name

    serverless_config {
      memory_size_in_mb = 2048
      max_concurrency   = 5
    }
  }
}

resource "aws_sagemaker_endpoint" "iris" {
  count                = var.model_data_url != "" ? 1 : 0
  name                 = "${var.project_name}-endpoint"
  endpoint_config_name = aws_sagemaker_endpoint_configuration.iris[0].name
}
