variable "aws_region" {
  description = "AWS region for all resources"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Prefix applied to all resource names"
  type        = string
  default     = "mlops-iris"
}

variable "model_data_url" {
  description = "S3 URI of the model artifact (e.g. s3://bucket/model.tar.gz). Leave empty in Phase 2."
  type        = string
  default     = ""
}

variable "sagemaker_image_uri" {
  description = "ECR URI for the scikit-learn inference container"
  type        = string
  default     = "683313688378.dkr.ecr.us-east-1.amazonaws.com/sagemaker-scikit-learn:1.2-1-cpu-py3"
}

variable "alert_email" {
  description = "Email address for CloudWatch alarm notifications"
  type        = string
  default     = "ulyssedelepoulle@gmail.com"
}
