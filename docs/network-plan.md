# Hybrid Cloud Security Portfolio — Network Address Plan

**Status:** DRAFT — NOT APPROVED FOR DEPLOYMENT
**Phase:** Phase 2 — Security Remediation
**Scope:** M02 Network Architecture and M11 Enterprise Hybrid Cloud Security Capstone
**Purpose:** Establish one documented reference for network address planning and validation.

---

## 1. Purpose and Scope

This document consolidates the network ranges identified in M02, M11,
and the local development environment.

It distinguishes:
- Observed and verified local network ranges.
- Proposed M02 and M11 network ranges.
- Network information that remains unverified.

This document is an architectural planning record. It does not authorize
deployment or modification of existing infrastructure.

## 2. Verified Local Network Inventory

The following values were observed from Docker network inspection and
the WSL IPv4 routing table.

| Environment | Network | CIDR | Gateway / Address | Status |
|---|---|---|---|---|
| WSL host | WSL interface network | 172.25.96.0/20 | 172.25.108.15 | Observed |
| Docker | Default bridge | 172.17.0.0/16 | 172.17.0.1 | Observed |
| Docker | mqtt-lab_default | 172.18.0.0/16 | 172.18.0.1 | Observed |
| Docker / Minikube | minikube | 192.168.49.0/24 | 192.168.49.1 | Observed |
| Docker / Minikube | m08-netpol-test | 192.168.58.0/24 | 192.168.58.1 | Observed |

Minikube profiles `minikube` and `m08-netpol-test` were reported as
stopped during inspection. Their Docker network definitions were observed;
this does not establish active Kubernetes cluster networking.

The stored Minikube profile metadata for both profiles records the
Kubernetes Service CIDR as `10.96.0.0/12`. Both profiles were stopped
during inspection, so this is stored configuration evidence, not live
cluster verification. The Pod CIDR was not identified in the inspected
profile and machine configuration files.

## 3. M02 Proposed AWS Subnets

The M02 Terraform configuration defines the following proposed subnet
design. These are local configuration values, not proof that the subnets
exist or are available in AWS.

| Name | Tier | Proposed CIDR | Availability Zone |
|---|---|---|---|
| app_a | Application | 172.31.48.0/24 | eu-north-1a |
| app_b | Application | 172.31.49.0/24 | eu-north-1b |
| data_a | Data | 172.31.50.0/24 | eu-north-1a |
| data_b | Data | 172.31.51.0/24 | eu-north-1b |

The configured AWS region is `eu-north-1`.

The M02 assessment document records the following existing AWS VPC
and subnet inventory:

| Resource | CIDR | Evidence status |
|---|---|---|
| Existing VPC | 172.31.0.0/16 | Recorded in M02 assessment |
| Existing subnet | 172.31.0.0/20 | Recorded in M02 assessment |
| Existing subnet | 172.31.16.0/20 | Recorded in M02 assessment |
| Existing subnet | 172.31.32.0/20 | Recorded in M02 assessment |

These values are documented M02 assessment evidence. They should be
reconfirmed through an authorized read-only AWS inventory before any
deployment decision.

## 4. M11 Proposed Addressing

The M11 Low-Level Design labels these ranges as illustrative proposals.

### 4.1 On-premises simulation

| Network | Proposed CIDR | Purpose |
|---|---|---|
| Enterprise services | 10.10.10.0/24 | User-facing and business services |
| Management | 10.10.20.0/24 | Restricted administration |
| Kubernetes workloads | 10.10.30.0/24 | Workload-facing segment |
| Observability | 10.10.40.0/24 | Metrics, dashboards and logs |
| IoT/OT simulation | 10.10.50.0/24 | MQTT and connected-device lab |

### 4.2 Hybrid transit

| Network | Proposed CIDR | Purpose |
|---|---|---|
| VPN transit | 10.10.254.0/30 | Proposed routed tunnel transit |

### 4.3 Cloud design

| Network | Proposed CIDR | Purpose |
|---|---|---|
| Public subnet A | 10.20.10.0/24 | Controlled public entry points |
| Private application subnet A | 10.20.20.0/24 | Private application workloads |
| Private management subnet A | 10.20.30.0/24 | Restricted management services |
| Private data subnet A | 10.20.40.0/24 | Private data services |

These ranges are not confirmed deployed networks.

## 5. Identified Differences

M02 proposes cloud subnets in the `172.31.48.0/24` through
`172.31.51.0/24` ranges.

M11 separately proposes cloud subnets in the `10.20.0.0/16` address
space, including `10.20.10.0/24` through `10.20.40.0/24`.

These are two different proposed cloud addressing schemes. They must
not be represented as one approved addressing plan until the actual
AWS VPC CIDR, existing subnet inventory, routing requirements and
address capacity have been validated.

The M02 Terraform configuration uses read-only AWS data sources and
proposed local values. Its current overlap expression uses exact CIDR
string membership and does not establish complete range-overlap safety.

## 6. Preliminary Overlap Assessment

The observed local ranges listed in Section 2 do not show a direct
overlap with the proposed M02 and M11 ranges listed in Sections 3 and 4.

This is a preliminary comparison only. It is not a complete overlap
validation because the following information remains unavailable or
unverified:

- Current AWS VPC associations and complete live subnet inventory.
- Kubernetes Pod CIDR and Service CIDR.
- Any additional host, VPN, remote-access or connected networks.
- Full routing and address-allocation constraints.

No claim is made that the complete hybrid network is non-overlapping.

### 6.1 M02 Proposed Subnet Range Check

A Python `ipaddress` range-overlap check was performed against the
three existing subnet CIDRs recorded in the M02 assessment.

Results:
- App A `172.31.48.0/24`: no overlap with the three recorded subnets.
- App B `172.31.49.0/24`: no overlap with the three recorded subnets.
- Data A `172.31.50.0/24`: no overlap with the three recorded subnets.
- Data B `172.31.51.0/24`: no overlap with the three recorded subnets.
- All six pairwise comparisons among the four proposed `/24` subnets:
  no overlap.

Scope limitation: this is a mathematical comparison against the
recorded M02 subnet inventory only. It does not confirm current AWS
state, additional VPC CIDR associations, unrecorded subnet allocations,
or complete hybrid-network non-overlap.

## 7. Required Validation

Before approving a unified address plan:

1. Obtain an authorized read-only confirmation of the actual AWS VPC CIDR.
2. Obtain the complete existing AWS subnet inventory and Availability Zones.
3. Confirm Kubernetes Pod and Service CIDRs from the applicable cluster configuration.
4. Confirm all relevant Docker, WSL host and other local network ranges.
5. Identify on-premises, VPN peer and remote-access network ranges.
6. Perform mathematical CIDR range-overlap checks, not exact-string comparisons.
7. Confirm subnet capacity and routing requirements.
8. Reconcile M02 and M11 proposals and document the selected design.
9. Review the final plan before any implementation approval.

## 8. Change and Safety Controls

- No AWS resource creation or modification is authorized by this document.
- No Terraform apply is authorized.
- No VPN, route, security group or network ACL changes are authorized.
- Existing Docker containers and networks must remain unchanged.
- Existing Minikube profiles must remain unchanged unless separately authorized.
- Any proposed CIDR change must be reviewed and supported by validation evidence.

## 9. Outstanding Items

| Item | Required Evidence | Status |
|---|---|---|
| Actual AWS VPC CIDR | M02 assessment records 172.31.0.0/16; reconfirm live state | Pending |
| Actual AWS subnet inventory | M02 records three /20 subnets; reconfirm live state and completeness | Pending |
| Kubernetes Pod CIDR | Cluster configuration evidence | Pending |
| Kubernetes Service CIDR | Both stored Minikube profiles record `10.96.0.0/12`; live confirmation pending | Pending |
| On-premises and VPN ranges | Confirmed network inventory | Pending |
| Complete CIDR overlap validation | Range-based validation results | Pending |
| Final unified M02/M11 addressing plan | Reviewed and approved network plan | Pending |

### 9.1 Historical AWS Assessment and Current Access Status

The M02 AWS account and network assessment dated 2026-12-24
records successful AWS CLI STS identity verification and
Terraform authentication through the `terraform-bridge`
profile using the AWS CLI credential process.

The historical assessment recorded:

- AWS Region: `eu-north-1`
- Existing VPC: `vpc-02e584d01e2312728`
- Existing VPC CIDR: `172.31.0.0/16`
- Terraform plan: 21 additions, 0 changes, 0 destructions
- No Terraform apply or destroy performed.
- No AWS infrastructure deployment performed.

Current WSL environment checks found no configured AWS CLI
profiles and no AWS configuration files in the inspected
WSL and Windows locations. The historical
`terraform-bridge` profile is therefore not currently
available in this environment.

This does not invalidate the historical assessment.
It means current live AWS verification remains pending
until authorized access is restored.

No AWS account creation, credential rotation or
infrastructure modification is authorized by this record.

## 10. Document Status

**Current status:** DRAFT — NOT APPROVED FOR DEPLOYMENT.

This document records observed local network information and proposed
architecture ranges. It does not certify production readiness, AWS
availability, VPN connectivity or complete network non-overlap.

## 11. Provisional M02/M11 Reconciliation Decision

### 11.1 Provisional planning reference

The M02 cloud addressing proposal is selected as the provisional
cloud addressing reference for further planning because it is
associated with the VPC CIDR and existing subnet inventory recorded
in the M02 assessment.

This is a planning decision only. It does not approve the proposed
subnets for deployment and does not confirm that the recorded AWS
state remains current.

The four M02 proposed subnet ranges remain:

- App A: `172.31.48.0/24`
- App B: `172.31.49.0/24`
- Data A: `172.31.50.0/24`
- Data B: `172.31.51.0/24`

### 11.2 Treatment of the M11 cloud proposal

The M11 cloud ranges (`10.20.10.0/24` through `10.20.40.0/24`)
remain documented as illustrative, unreconciled proposals.

They must not be treated as an additional approved AWS VPC address
space or silently substituted for the M02 proposal.

The M11 public subnet and private management subnet roles require
further architecture and routing review. Their necessity, placement,
and mapping to the M02 design have not yet been established.

### 11.3 Outstanding decisions and evidence

The following items remain open before a unified plan can be approved:

- Reconfirm the actual AWS VPC CIDR and complete live subnet inventory
  through authorized read-only validation.
- Confirm whether the M02 proposed subnet layout satisfies the
  required public, application, management and data network roles.
- Confirm Kubernetes Pod CIDR and the live Service CIDR.
- Confirm on-premises, VPN peer and remote-access CIDR allocations.
- Validate all address ranges using mathematical CIDR overlap checks.
- Review routing, connectivity, subnet capacity and security boundaries.
- Obtain review and explicit approval of the final unified plan.

### 11.4 Decision status

Status: PROVISIONAL PLANNING REFERENCE — NOT APPROVED FOR DEPLOYMENT.

No AWS resources, Terraform state, VPN configuration, routes,
security groups or network ACLs are authorized to be changed by
this reconciliation record.
