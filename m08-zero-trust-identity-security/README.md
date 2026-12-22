# M08 — Zero Trust Architecture & Identity Security

## Objective
Design and validate a least-privilege Zero Trust access model in a local Kubernetes lab.

## Core principles
- Never trust implicitly; verify each access request.
- Enforce least privilege.
- Use explicit identity and authorization policies.
- Apply network segmentation.
- Continuously validate access decisions.

## Completed lab activities
1. Document the Zero Trust architecture and trust boundaries.
2. Create dedicated Kubernetes service identities.
3. Define least-privilege RBAC roles and bindings.
4. Validate allowed and denied API operations (6/6 tests passed).
5. Design four namespace-scoped NetworkPolicies; client-side dry-run validation passed (4/4). Enforcement was not tested because the current CNI is kindnet.
6. Preserve RBAC and NetworkPolicy validation evidence and document limitations.

## Scope and safety
All implementation and testing will use the local Minikube cluster. Existing M04 observability and M07 SOC resources must remain unchanged. No cloud resources will be deployed.

## Validation results
- RBAC authorization tests: 6/6 passed, including expected allowed and denied operations.
- NetworkPolicy manifests: 4/4 passed `kubectl apply --dry-run=client` validation.
- NetworkPolicy enforcement: not verified; policies were not applied to the cluster, and the current kindnet CNI does not provide NetworkPolicy enforcement by default.

## Evidence
- `validation/rbac-validation.json`
- `validation/network-policy-validation.json`
