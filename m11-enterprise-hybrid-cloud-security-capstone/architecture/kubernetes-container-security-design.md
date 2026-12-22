# M11.03 Kubernetes and Container Security Design

## 1. Objective

Integrate the existing M03 Kubernetes and container security work into the enterprise hybrid cloud capstone. Existing module artifacts are reused; this document does not redeploy or modify the Kubernetes cluster.

## 2. Kubernetes Security Architecture

The proposed enterprise workload architecture uses namespace isolation, least-privilege RBAC, Pod Security Standards, resource governance, restricted service-account access, and network segmentation.

Existing lab artifacts are distributed across separate namespaces. They are independent module configurations and must not be interpreted as one already-deployed enterprise namespace design.

## 3. Pod and Container Security

The existing PSS secure-pod manifest specifies:
- Non-root execution using UID 1000.
- RuntimeDefault seccomp profile.
- Privilege escalation disabled.
- Read-only container root filesystem.
- All Linux capabilities dropped.
- ServiceAccount token automount disabled.

The manifest uses namespace `security-lab` and image `busybox:1.36`.

M05 separately provides a hardened application container configuration and image-scanning evidence. The M05 application image and the M03 BusyBox pod are distinct test artifacts.

## 4. Resource Governance

The existing resource-governance manifest defines namespace `platform-lab`.

ResourceQuota:
- CPU requests: 1500m.
- Memory requests: 2Gi.
- CPU limits: 3.
- Memory limits: 4Gi.
- Maximum pods: 20.
- Services: 10.
- ConfigMaps: 20.
- Secrets: 20.
- PersistentVolumeClaims: 5.

LimitRange:
- Minimum container CPU: 50m.
- Minimum container memory: 64Mi.
- Maximum container CPU: 1.
- Maximum container memory: 1Gi.
- Default CPU request: 100m.
- Default memory request: 128Mi.
- Default CPU limit: 500m.
- Default memory limit: 512Mi.

## 5. Identity and RBAC

M08 defines namespace-scoped Roles and RoleBindings in `m08-zero-trust`.

- Analyst role: get, list, and watch Pods.
- Auditor role: get, list, and watch Pods and Events.
- ServiceAccounts: `m08-analyst` and `m08-auditor`.
- Existing M08 RBAC validation result: 6/6 PASS.

These are namespace-scoped permissions. They do not establish enterprise-wide IAM or privileged access management.

## 6. Network Segmentation

Existing NetworkPolicy artifacts include:
- M03 client-to-web HTTP egress policy.
- M08 default-deny ingress and egress.
- M08 DNS egress allowance.
- M08 client-to-target ingress and egress restrictions.

The M08 policy manifest is explicitly marked DESIGN ONLY. The lab uses kindnet, and NetworkPolicy enforcement is not supported in the current environment. YAML validation does not prove traffic enforcement.

The policies must be revalidated with a NetworkPolicy-capable CNI before production use. No CNI replacement or cluster change is authorized by this capstone step.

## 7. Image and Supply Chain Security

Reuse M05 and M06 controls:
- Hardened container image configuration.
- Trivy image scanning.
- Dependency and source-code security checks.
- CI/CD build and security validation.
- SBOM generation and artifact retention.

Existing scan limitations and findings remain documented in their original module evidence.

## 8. Existing Artifact References

- `application-01/manifests/pss/pss-secure-pod.yaml`
- `application-01/manifests/network-policy/allow-web-http-egress.yaml`
- `application-01/resource-governance.yaml`
- `application-01/evidence/`
- `m08-zero-trust-identity-security/rbac/m08-rbac.yaml`
- `m08-zero-trust-identity-security/network-policies/m08-network-policies.yaml`
- `m08-zero-trust-identity-security/validation/`
- `m05-linux-docker-security/`
- `m06-devsecops-supply-chain/`

## 9. Current Status and Limitations

- Status: INTEGRATED DESIGN USING EXISTING MODULE ARTIFACTS.
- Existing M03 and M08 validation results are reused, not rerun here.
- The manifests use multiple separate namespaces.
- NetworkPolicy enforcement is not established with the current kindnet CNI.
- The M08 NetworkPolicy YAML remains design-only.
- No Kubernetes resources or CNI configuration were changed.
- No production cluster deployment or enterprise-wide security certification is claimed.

## 10. Acceptance Criteria

- Existing security controls are mapped into the enterprise design.
- RBAC and resource governance are documented.
- Pod and container hardening controls are documented.
- NetworkPolicy enforcement limitations are explicit.
- Existing module evidence is referenced.
- No existing module or cluster resource is disrupted.
