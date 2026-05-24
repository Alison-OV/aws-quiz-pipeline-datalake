terraform {
  required_version = ">= 1.0.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region                      = "us-east-1"
  access_key                  = "test"
  secret_key                  = "test"
  skip_credentials_validation = true
  skip_metadata_api_check     = true
  skip_requesting_account_id  = true

  # Redirección de endpoints hacia tu LocalStack local
  endpoints {
    sqs = "http://localhost:4566"
    s3  = "http://localhost:4566"
  }
}

# Crear la Cola SQS automáticamente
resource "aws_sqs_queue" "quiz_submission_queue" {
  name                      = "quiz-submission"
  delay_seconds             = 0
  max_message_size          = 262144
  message_retention_seconds = 86400
  receive_wait_time_seconds = 5
}

# Crear el Bucket S3 para tu Data Lake de respaldo externo si es necesario
resource "aws_s3_bucket" "datalake_bucket" {
  bucket = "quiz-datalake-aws"
}