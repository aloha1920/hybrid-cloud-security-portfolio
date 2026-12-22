# M08 Zero Trust Architecture Design

## Security objective
Apply explicit identity verification, least-privilege authorization, and namespace-level network segmentation in the local Kubernetes environment.

## Trust boundaries
1. Human operator to Kubernetes API server.
2. ServiceAccount identity to Kubernetes API authorization.
3. Workload-to-workload communication across namespaces.
4. Application access to protected Kubernetes resources.

## Identity model
- m08-analyst: read-only access to approved workload metadata.
- m08-auditor: read-only access to approved audit-related resources.
- default ServiceAccount: no additional permissions.
- No custom identity receives cluster-admin privileges.

## Authorization model
Kubernetes RBAC grants only explicitly required verbs and resources. Access is validated using positive and negative authorization tests.

## Network security model
Proposed namespace-scoped NetworkPolicies define workload communication restrictions. The manifests include explicit DNS and approved application flows. Enforcement remains unverified because the current cluster CNI is kindnet and the policies have not been applied.

## Continuous validation
Review identity bindings, test allowed and denied API operations, and retain evidence. Network-policy behavior must be tested in an isolated environment with a NetworkPolicy-capable CNI before claiming enforcement.

## Limitations
This local lab does not implement enterprise identity federation, MFA, device posture verification, or a production policy engine.
