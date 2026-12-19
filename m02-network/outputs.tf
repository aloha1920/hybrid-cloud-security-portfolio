output "network_assessment" {
  description = "Read-only assessment of the existing VPC."
  value = {
    vpc_id       = data.aws_vpc.existing.id
    cidr         = data.aws_vpc.existing.cidr_block
    subnet_count = length(data.aws_subnet.existing)
  }
}
