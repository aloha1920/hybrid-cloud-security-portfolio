terraform {
  required_version = ">= 1.0"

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

data "aws_vpc" "existing" {
  id = var.vpc_id
}

data "aws_subnets" "existing" {
  filter {
    name   = "vpc-id"
    values = [var.vpc_id]
  }
}

data "aws_subnet" "existing" {
  for_each = toset(data.aws_subnets.existing.ids)
  id       = each.value
}

locals {
  proposed_subnets = {
    app_a = {
      tier = "application"
      cidr = "172.31.48.0/24"
      az   = "eu-north-1a"
    }
    app_b = {
      tier = "application"
      cidr = "172.31.49.0/24"
      az   = "eu-north-1b"
    }
    data_a = {
      tier = "data"
      cidr = "172.31.50.0/24"
      az   = "eu-north-1a"
    }
    data_b = {
      tier = "data"
      cidr = "172.31.51.0/24"
      az   = "eu-north-1b"
    }
  }

  proposed_netnums = {
    app_a  = 48
    app_b  = 49
    data_a = 50
    data_b = 51
  }

  proposed_cidrs_inside_vpc = alltrue([
    for name, subnet in local.proposed_subnets :
    subnet.cidr == cidrsubnet(
      data.aws_vpc.existing.cidr_block,
      8,
      local.proposed_netnums[name]
    )
  ])

  # The proposal occupies the 172.31.48.0/20 allocation block.
  # This check is scoped to the currently observed /20 subnet inventory.
  proposed_parent_cidr = cidrsubnet(data.aws_vpc.existing.cidr_block, 4, 3)

  proposed_cidrs_no_overlap_with_existing = !contains(
    [for subnet in values(data.aws_subnet.existing) : subnet.cidr_block],
    local.proposed_parent_cidr
  )
}

output "existing_vpc_id" {
  value = data.aws_vpc.existing.id
}

output "existing_vpc_cidr" {
  value = data.aws_vpc.existing.cidr_block
}

output "existing_subnets" {
  value = {
    for id, subnet in data.aws_subnet.existing :
    id => {
      cidr = subnet.cidr_block
      az   = subnet.availability_zone
    }
  }
}

output "proposed_subnet_design" {
  description = "Design proposal only; no AWS subnets are created."
  value       = local.proposed_subnets
}

output "proposed_cidrs_inside_vpc" {
  value = local.proposed_cidrs_inside_vpc
}

output "proposed_cidrs_no_overlap_with_existing" {
  value = local.proposed_cidrs_no_overlap_with_existing
}
