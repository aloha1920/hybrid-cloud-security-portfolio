# M02 — AWS Hybrid Cloud & Network Assessment

**Status:** Discovery and design preparation completed; deployment not performed.  
**AWS Region:** `eu-north-1` (Stockholm)  
**Repository:** `hybrid-cloud-security-portfolio`

## Executive summary

M02 progressed through read-only inspection of the existing AWS VPC, subnet, route-table, Network ACL and default Security Group configuration. AWS CLI authentication and a Terraform credential-process bridge were verified. Terraform successfully initialized, validated and planned a read-only discovery configuration.

No AWS resources were created, modified or deleted. No `terraform apply` was run.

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

## 6. Terraform read-only discovery

Working directory: `m02-network/`

Verified:
- `terraform init -input=false`: successful.
- `terraform fmt -recursive`: successful.
- `terraform validate`: successful after correcting an unsupported function reference and an output/local name mismatch.
- `AWS_PROFILE=terraform-bridge terraform plan -input=false -lock=false`: successful.

The plan read the existing VPC and its three subnets and proposed output values only. It did not propose AWS resource creation, modification or deletion. Applying the plan would write Terraform state outputs, but is not needed for this assessment and was not done.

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

## 8. Hybrid connectivity and open design decisions

The on-premises LAN CIDR has not yet been supplied. Therefore IP overlap with the on-premises network is not assessed, and VPN/Direct Connect routing is not designed yet.

Application ports, egress requirements, DNS needs and private workload update paths are also not yet defined. NAT Gateway remains deferred pending a cost and architecture review.

## 9. Next steps

1. Confirm on-premises LAN CIDR and check for address overlap.
2. Confirm application ports, traffic flows, DNS and egress requirements.
3. Finalize private subnet and route-table design.
4. Design least-privilege Security Groups and decide whether custom NACLs are warranted.
5. Review Terraform plan and any estimated AWS costs.
6. Obtain explicit approval before any deployment.
7. Test, document and add deployment evidence only after approved implementation.

## Change-control statement

This M02 work was limited to inspection and Terraform planning. No AWS infrastructure changes were made, and no `terraform apply` was executed.
