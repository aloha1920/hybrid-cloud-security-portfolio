# Network CIDR Reconciliation Review Checklist

**Project:** Hybrid Cloud & Security Architect Portfolio
**Phase:** Phase 2 — Security Remediation
**Issue:** #1 — Single Network Address Plan (CIDR)
**Status:** PENDING REVIEW — NOT APPROVED FOR DEPLOYMENT

## 1. AWS VPC and Subnets

- [ ] Confirm the AWS account and region through an authorized read-only review.
- [ ] Confirm the live VPC ID and primary IPv4 CIDR.
- [ ] Record all associated secondary VPC CIDRs, if any.
- [ ] Inventory all existing subnets and their CIDRs.
- [ ] Record subnet availability zones and intended roles.
- [ ] Compare live values with `docs/network-plan.md`.
- [ ] Check proposed M02 subnets against the complete live inventory.
- [ ] Record evidence and any discrepancies.

## 2. Kubernetes Networks

- [ ] Identify the authoritative Kubernetes cluster and context.
- [ ] Confirm the actual Pod CIDR or per-node Pod CIDR allocation.
- [ ] Confirm the actual Service CIDR from cluster configuration.
- [ ] Confirm whether multiple Pod CIDRs or address families are used.
- [ ] Compare Pod and Service CIDRs with VPC, on-premises and VPN ranges.
- [ ] Record the source and date of each observation.

## 3. On-Premises Networks

- [ ] Obtain the authoritative on-premises IP address inventory from the network owner.
- [ ] Confirm enterprise services CIDR.
- [ ] Confirm management CIDR.
- [ ] Confirm Kubernetes workload CIDR.
- [ ] Confirm observability CIDR.
- [ ] Confirm IoT/OT CIDR, where applicable.
- [ ] Identify any additional LAN, WAN, guest or reserved ranges.
- [ ] Check for overlaps with cloud and Kubernetes networks.

## 4. VPN and Routing

- [ ] Confirm the approved VPN transit CIDR.
- [ ] Confirm customer gateway and cloud gateway addressing.
- [ ] Review local and remote route advertisements.
- [ ] Check for overlapping routes and unintended route propagation.
- [ ] Confirm routing ownership and documented change approval.
- [ ] Record VPN status without changing configuration.

## 5. Complete CIDR Reconciliation

- [ ] Consolidate all confirmed CIDRs into one authoritative inventory.
- [ ] Identify parent networks separately from leaf subnets.
- [ ] Check all IPv4 overlaps using full network-range comparisons.
- [ ] Check IPv6 ranges if present.
- [ ] Review reserved, future and undocumented address ranges.
- [ ] Update the validator with reviewed, authoritative data only.
- [ ] Rerun syntax checks and unit tests.
- [ ] Record validation output and SHA-256 hashes.
- [ ] Update `docs/network-plan.md` and the evidence report after review.

## 6. Review and Approval

- [ ] AWS/network owner review completed.
- [ ] Kubernetes/platform owner review completed.
- [ ] On-premises/network owner review completed.
- [ ] Security architecture review completed.
- [ ] All discrepancies resolved or documented as accepted risks.
- [ ] Final unified CIDR plan approved by authorized owners.
- [ ] Approval evidence and review date recorded.

## 7. Safety Boundaries

- Read-only inspection unless separately authorized.
- No Terraform apply.
- No AWS resource creation, modification or deletion.
- No VPN, route, firewall or network configuration changes.
- No Kubernetes network configuration changes.
- No production deployment.
- Do not expose credentials, tokens or private keys in evidence.

**Exit criterion:** All authoritative CIDRs are confirmed, overlap checks are complete, discrepancies are resolved, and authorized owners have approved the unified network plan.

**Current status:** Checklist prepared; verification and approval remain pending.
