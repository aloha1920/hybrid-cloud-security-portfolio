# M08 — Zero Trust Architecture & Identity Security

## Objective
Design and validate a least-privilege Zero Trust access model in a local Kubernetes lab.

## Core principles
- Never trust implicitly; verify each access request.
- Enforce least privilege.
- Use explicit identity and authorization policies.
- Apply network segmentation.
- Continuously validate access decisions.

## Planned lab activities
1. Document the Zero Trust architecture and trust boundaries.
2. Create dedicated Kubernetes service identities.
3. Define least-privilege RBAC roles and bindings.
4. Validate allowed and denied API operations (6/6 tests passed).
5. Design namespace network segmentation; defer enforcement testing until a NetworkPolicy-capable CNI is available.
6. Preserve validation evidence and document limitations.

## Scope and safety
All implementation and testing will use the local Minikube cluster. Existing M04 observability and M07 SOC resources must remain unchanged. No cloud resources will be deployed.
