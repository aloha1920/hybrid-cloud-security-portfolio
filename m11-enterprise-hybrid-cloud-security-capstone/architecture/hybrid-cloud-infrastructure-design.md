# M11.02 Hybrid Cloud Infrastructure Design

## 1. Objective

Define the proposed hybrid infrastructure integration between the local security lab and an existing AWS environment. This document reuses the M02 Terraform assessment and does not authorize cloud resource deployment.

## 2. Existing M02 Terraform Scope

The M02 configuration uses:
- Terraform AWS provider version constraint `~> 5.0`.
- Default AWS region `eu-north-1`.
- An existing VPC data source.
- Existing subnet inventory data sources.
- Proposed application and data subnet definitions.

The configuration contains data sources, locals, variables, and outputs. It does not define AWS resource creation blocks.

## 3. Proposed Network Addressing

M02 proposes:
- Application subnet A: `172.31.48.0/24`
- Application subnet B: `172.31.49.0/24`
- Data subnet A: `172.31.50.0/24`
- Data subnet B: `172.31.51.0/24`

The M11 LLD separately illustrates cloud ranges under `10.20.0.0/16`. These two proposals are not yet reconciled and must not be treated as one approved addressing plan.

## 4. Hybrid Connectivity

Proposed connectivity:
- Local/on-premises simulation remains isolated from production networks.
- A site-to-site VPN is an architectural proposal only.
- Route allowlists must restrict traffic to approved networks.
- Cloud application and data tiers should use private network paths.
- No public exposure of data services is intended.

No VPN, route, gateway, security group, or network ACL has been deployed by this capstone step.

## 5. Security Controls

- Apply least-privilege IAM roles and policies.
- Separate application, data, and management network tiers.
- Restrict inbound and east-west traffic.
- Use encryption in transit for approved hybrid communication.
- Log network and identity events for security monitoring.
- Validate DNS and private service resolution before implementation.

## 6. Validation Requirements

Before any deployment:
1. Confirm the actual VPC CIDR and subnet inventory.
2. Reconcile M02 and M11 proposed CIDR ranges.
3. Perform complete CIDR range-overlap validation, not exact-string comparison.
4. Confirm available address capacity and availability zones.
5. Review route tables, security groups, and network ACLs.
6. Confirm VPN requirements, peer ownership, and routing boundaries.
7. Review Terraform plan and obtain explicit authorization.

## 7. Current Status and Limitations

- Status: DESIGN ONLY.
- M02 Terraform is an existing-network read-only assessment.
- No Terraform apply has been authorized or performed.
- No AWS resources have been created or modified.
- No VPN connectivity has been established or tested.
- No claim is made that proposed CIDRs are currently available or non-overlapping.
- The M02 overlap check does not establish complete CIDR range-overlap safety.
- Actual cloud state requires authorized read-only validation.

## 8. Acceptance Criteria

- Existing infrastructure is not modified.
- M02 read-only scope is preserved.
- CIDR differences are documented.
- Hybrid connectivity and trust boundaries are specified.
- Deployment remains blocked pending validation and explicit approval.

## Network Address Plan Reference

See the portfolio-wide [Network Address Plan](../../docs/network-plan.md)
for the consolidated comparison of M02 and M11 proposed CIDR ranges,
recorded network inventory, validation gaps and change-control status.

The plan remains a draft and does not authorize infrastructure changes.
