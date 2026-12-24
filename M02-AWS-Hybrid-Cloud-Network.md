# M02 — AWS Hybrid Cloud & Network Assessment

**Status:** Architecture design and Terraform validation completed; deployment not performed.  
**AWS Region:** `eu-north-1` (Stockholm)  
**Repository:** `hybrid-cloud-security-portfolio`

## Executive summary

M02 progressed from read-only inspection of the existing AWS network to a proposed multi-AZ network architecture documented in Terraform. The design includes private application and data subnets, dedicated route tables, an internet-facing Application Load Balancer, a target group and least-privilege Security Group rules. AWS CLI authentication and the Terraform credential-process bridge were verified; Terraform initialization, formatting, validation and planning succeeded.

The latest Terraform plan proposes 21 resources to add, 0 to change and 0 to destroy. These are planned resources only: no AWS resources were created, modified or deleted, and no `terraform apply` was run.

## 1. Existing VPC and subnets

VPC:
- ID: `vpc-02e584d01e2312728`
- CIDR: `172.31.0.0/16`
- Region: `eu-north-1`

Observed subnets:

| Subnet ID | CIDR | Availability Zone | MapPublicIpOnLaunch |
|---|---|---|---|
| `subnet-078f3a30324b18930` | `172.31.0.0/20` | `eu-north-1c` | true |
| `subnet-068460171a75986a9` | `172.31.16.0/20` | `eu-north-1a` | true |
| `subnet-0f07ccfe93fc2aef5` | `172.31.32.0/20` | `eu-north-1b` | true |

## 2. Route table and Internet Gateway

Only one route table was returned by the VPC-scoped route-table query:
- Main route table: `rtb-0895f96b9305d2e1e`
- Main association state: `associated`
- `172.31.0.0/16` → local (active)
- `0.0.0.0/0` → Internet Gateway `igw-0eef55106c13efe0b` (active)

It has no explicit subnet associations. Therefore, the three observed subnets, which have no explicit associations in the returned route-table inventory, use the main route table. They have a route to the Internet Gateway. This alone does not prove that every resource has a public IP or is reachable from the Internet.

No NAT Gateway route was present in the inspected route table.

## 3. Network ACL

Default Network ACL:
- ID: `acl-0753b97656acb6e9a`
- Associated with all three observed subnets.
- Inbound rule 100: allow all protocols from `0.0.0.0/0`.
- Outbound rule 100: allow all protocols to `0.0.0.0/0`.
- Rule 32767: default deny rule for inbound and outbound.

Assessment: this is a permissive default NACL. It should not be treated as a production security baseline without reviewing application flows and the intended subnet security model.

## 4. Default Security Group

Observed default Security Group:
- ID: `sg-0d921ad4ca3dfb3b9`
- Inbound: all traffic, with source restricted to the same Security Group.
- Outbound: all traffic to `0.0.0.0/0`.

No new Security Groups were created. Workload-specific Security Groups should use least-privilege rules once application ports and communication flows are known.

## 5. Identity, authentication and cost guardrails

- AWS CLI STS identity check succeeded.
- Terraform uses the `terraform-bridge` profile, which obtains temporary credentials through the AWS CLI credential process.
- AWS Builder ID MFA was activated and verified. This is not proof that root-account MFA is configured.
- No IAM users were observed in the inspected account view.
- A budget named `My Zero-Spend Budget` was observed with a USD 1 monthly budget and an alert threshold above USD 0.01. Budget alerts are notifications, not a hard spending cap.
- No budget or identity settings were changed during this work.

## 6. Terraform architecture and validation

Working directory: `m02-network/`

Verified:
- `terraform init -input=false -plugin-dir="$PWD/.terraform/providers"`: successful with AWS provider `v5.100.0`.
- `terraform fmt -check -recursive`: successful.
- `terraform validate`: successful.
- `AWS_PROFILE=terraform-bridge terraform plan -input=false -lock=false -out=m02-review.tfplan`: successful.

The latest plan reports **21 to add, 0 to change and 0 to destroy**. The planned resources are proposed Terraform configuration only; the plan file is local and excluded from version control. No `terraform apply` was executed, and no AWS resources were created, modified or deleted.

## 7. Proposed private subnet layout

The following is a design proposal only:

| Tier | Proposed CIDR | Availability Zone |
|---|---|---|
| App A | `172.31.48.0/24` | `eu-north-1a` |
| App B | `172.31.49.0/24` | `eu-north-1b` |
| Data A | `172.31.50.0/24` | `eu-north-1a` |
| Data B | `172.31.51.0/24` | `eu-north-1b` |

The four proposed /24 ranges are inside the observed VPC CIDR and outside the three observed /20 subnet ranges. Terraform plan outputs confirmed:
- `proposed_cidrs_inside_vpc = true`
- `proposed_cidrs_no_overlap_with_existing = true`

The no-overlap check in this discovery configuration is scoped to the currently observed subnet inventory and its /20 allocation pattern. Before deployment, re-check all VPC CIDR associations, subnet reservations, current subnet inventory and any additional network allocations.

No subnet, route table, route, NAT Gateway or Security Group has been deployed.

## 8. Hybrid connectivity and private subnet egress decision

**Selected hybrid connectivity: AWS Site-to-Site VPN.** It is the initial design choice because it provides encrypted IPsec connectivity and is a simpler, lower-commitment starting point than provisioning AWS Direct Connect. Direct Connect is deferred unless sustained throughput, predictable network performance or business requirements justify its additional service and circuit costs.

The on-premises LAN CIDR has not yet been supplied. Therefore address overlap cannot yet be verified, and exact VPN routes, customer-gateway details and route propagation remain deployment prerequisites. The VPN is a documented design decision, not a deployed connection.

**Private subnet egress:** no NAT Gateway in the initial design. Application and data subnets remain without a default route to the public Internet. Add only the required VPC endpoints for AWS service access (for example, an S3 gateway endpoint and interface endpoints such as Systems Manager where needed). Endpoint selection must be based on actual workload dependencies and cost. If application workloads later require general outbound Internet access, reassess NAT Gateway or another controlled egress design rather than opening direct Internet access from private subnets.

DNS forwarding/resolution between on-premises and AWS, required application flows, and the on-premises routing policy must be confirmed before implementation.

## 9. Deployment prerequisites and next steps

1. Obtain the on-premises LAN CIDR; verify it against every VPC CIDR association and subnet allocation.
2. Confirm VPN peer details, BGP/static routing choice, DNS requirements and permitted on-premises-to-AWS traffic.
3. Confirm application dependencies and select only the necessary VPC endpoints; revisit NAT only if general outbound Internet access is required.
4. Before deployment, re-check all live VPC/subnet allocations and strengthen CIDR overlap validation beyond the currently observed /20 subnet inventory.
5. Review the final Terraform plan and estimated AWS costs, then obtain explicit deployment approval.
6. Implement and test only after approval. HTTPS listener setup additionally requires a validated domain and an ACM certificate in `eu-north-1`; the target group requires registered, healthy application targets.

## Change-control statement

This M02 deliverable includes architecture design and Terraform configuration/plan review. The latest plan proposes 21 resources to add, 0 to change and 0 to destroy. **No AWS infrastructure changes were made and no `terraform apply` was executed.** VPN connectivity, VPC endpoints and any future NAT Gateway remain design decisions/prerequisites and have not been provisioned.

## Network Address Plan Reference

See the portfolio-wide [Network Address Plan](docs/network-plan.md)
for the consolidated comparison of M02 and M11 proposed CIDR ranges,
recorded network inventory, validation gaps and change-control status.

The plan remains a draft and does not authorize infrastructure changes.
