# M11.05 IAM and Zero Trust Security Design

## 1. Objective

Integrate the existing M08 Zero Trust and identity security work into the enterprise hybrid cloud capstone. Existing RBAC and NetworkPolicy artifacts are reused without modifying the Kubernetes cluster.

## 2. Identity Architecture

The enterprise design uses:
- Centralized identity governance for workforce identities.
- Strong authentication and MFA for privileged and remote access.
- Least-privilege authorization.
- Role-based access control for Kubernetes workloads.
- Separate human and workload identities.
- Periodic access reviews and prompt access revocation.
- Auditable authentication and authorization events.

Centralized cloud identity integration is a proposed design and has not been deployed or tested.

## 3. Existing Kubernetes RBAC

M08 defines namespace-scoped Roles and RoleBindings in namespace `m08-zero-trust`.

Analyst:
- get, list, watch Pods.
- No Secrets read permission.
- No Pod deletion permission.

Auditor:
- get, list, watch Pods and Events.
- No Secrets read permission.
- No Pod creation permission.

Existing RBAC validation:
- 6 tests executed.
- 6 passed.
- 0 failed.

## 4. Workload Identity and Service Accounts

The M08 RBAC RoleBindings reference:
- `m08-analyst`
- `m08-auditor`

These are ServiceAccount subjects in the RoleBindings. The inspected M08 artifact inventory did not contain a separate ServiceAccount YAML file in the `iam/` directory.

A production workload identity design should use dedicated ServiceAccounts, disable unnecessary token automount, and grant only the minimum required permissions.

## 5. Zero Trust Network Controls

M08 NetworkPolicy design includes:
- Default-deny ingress and egress.
- Explicit DNS egress to CoreDNS.
- Client-to-target ingress on TCP 8080.
- Client-to-target egress on TCP 8080.

Validation:
- Four NetworkPolicy manifests passed client-side dry-run validation.
- The policies were not applied to the cluster.
- The observed CNI is kindnet.
- NetworkPolicy traffic enforcement has not been demonstrated.

A NetworkPolicy-capable CNI and isolated traffic testing are required before claiming enforcement.

## 6. Enterprise IAM Controls

Proposed controls:
- MFA for privileged and remote users.
- Centralized identity provider integration.
- Least-privilege cloud IAM roles.
- Privileged access management with approval and session auditing.
- Separation of duties for administrators, operators, and auditors.
- Joiner, mover, and leaver identity lifecycle procedures.
- Periodic access certification.
- Authentication and authorization event monitoring.

These controls are enterprise design requirements, not verified existing deployments.

## 7. Identity Monitoring

Forward relevant identity events to the SOC/SIEM:
- Successful and failed authentication.
- Privileged role and policy changes.
- ServiceAccount and RBAC modifications.
- Unusual access attempts.
- Access denial events.
- Cloud identity and permission changes.

Correlate identity events with Kubernetes audit and infrastructure logs where available.

## 8. Existing Artifact References

- `m08-zero-trust-identity-security/architecture/zero-trust-architecture.md`
- `m08-zero-trust-identity-security/rbac/m08-rbac.yaml`
- `m08-zero-trust-identity-security/network-policies/m08-network-policies.yaml`
- `m08-zero-trust-identity-security/validation/rbac-validation.json`
- `m08-zero-trust-identity-security/validation/network-policy-validation.json`
- `m08-zero-trust-identity-security/validation/network-policy-validation.md`

## 9. Current Status and Limitations

- Status: INTEGRATED ZERO TRUST DESIGN USING M08 EVIDENCE.
- RBAC validation: 6/6 PASS.
- NetworkPolicy YAML validation: 4/4 PASS.
- NetworkPolicy enforcement: NOT VERIFIED.
- Cloud IAM integration: DESIGN ONLY.
- MFA and PAM integration: PROPOSED, NOT TESTED.
- No cluster or cloud IAM resources were modified.
- No enterprise-wide identity certification is claimed.

## 10. Acceptance Criteria

- Existing RBAC permissions and test results are documented.
- Human and workload identity boundaries are defined.
- Least privilege and separation of duties are specified.
- NetworkPolicy limitations are explicit.
- IAM monitoring requirements are documented.
- Cloud IAM, MFA, and PAM implementation remains subject to authorization and validation.
