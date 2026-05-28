output "s3_bucket_name" {
  description = "S3 bucket that stores model artifacts"
  value       = aws_s3_bucket.model_artifacts.bucket
}

output "sagemaker_role_arn" {
  description = "IAM role ARN used by SageMaker"
  value       = aws_iam_role.sagemaker_execution.arn
}

output "endpoint_name" {
  description = "SageMaker endpoint name (available after Phase 3)"
  value       = var.model_data_url != "" ? aws_sagemaker_endpoint.iris[0].name : "not deployed yet - set model_data_url in Phase 3"
}
