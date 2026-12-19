variable "aws_region" {
  description = "AWS region for the M02 network assessment"
  type        = string
  default     = "eu-north-1"
}

variable "vpc_id" {
  description = "Existing VPC to inspect; no VPC will be created"
  type        = string
  default     = "vpc-02e584d01e2312728"
}
