# Application 01 — Kubernetes Platform Security & Resource Governance

## Project Overview

This project demonstrates the implementation and validation of Kubernetes platform security and namespace-level resource governance.

The lab focuses on resource controls, least-privilege access management, workload hardening, Pod Security Standards, and network traffic isolation using Kubernetes-native security controls and Calico CNI.

## Objectives

- Enforce namespace-level resource governance.
- Apply CPU and memory constraints using ResourceQuota and LimitRange.
- Implement least-privilege access using Kubernetes RBAC.
- Enforce Pod Security Standards (PSS) at the restricted level.
- Harden workloads with non-root execution, seccomp, dropped capabilities, and a read-only root filesystem.
- Deploy Calico CNI and enforce ingress and egress NetworkPolicies.
- Validate security controls through practical tests.
- Maintain evidence and SHA-256 integrity checks.

## Lab Architecture

The project uses separate local Kubernetes lab environments for resource governance/RBAC, network security, and workload security validation.

### Environment 1 — Resource Governance and RBAC

- Platform: Docker Desktop Kubernetes
- Kubernetes version: v1.36.1
- Namespace: platform-lab
- Container image: busybox:1.36

### Environment 2 — Network Security

- Platform: kind
- Cluster context: kind-netpol-lab
- Kubernetes version: v1.36.1
- CNI: Calico v3.33.1
- Pod CIDR: 192.168.0.0/16
- Application namespace: netpol-test
- Client namespace: netpol-client

### Environment 3 — Pod Security and Workload Hardening

- Platform: Minikube (Docker driver)
- Cluster context: minikube-calico
- Kubernetes version observed: v1.37.0
- Namespace: security-lab
- Workload: pss-secure-pod
- Image: busybox:1.36

## Security Controls Implemented

### 1. Resource Governance

Implemented:
- Kubernetes Namespace
- ResourceQuota
- LimitRange

ResourceQuota enforces namespace-level limits for CPU, memory, Pods, Services, ConfigMaps, Secrets and PersistentVolumeClaims.

LimitRange defines minimum and maximum resource constraints and injects default CPU and memory requests and limits.

Validation results:
- Default resource values injected successfully.
- Pod within configured limits accepted.
- Pod exceeding maximum limits rejected.
- Pod exceeding available CPU request quota rejected.

Status: VALIDATED

### 2. Role-Based Access Control (RBAC)

Implemented:
- ServiceAccount: pod-reader
- Role: pod-reader
- RoleBinding: pod-reader-binding
- Scope: namespace-level access

Allowed permissions:
- get pods
- list pods
- watch pods

Denied permissions:
- delete pods
- get secrets

Validation results:
- Pod read authorization: PASS
- Pod deletion authorization: DENIED
- Secret read authorization: DENIED
- Real API Pod request: HTTP 200
- Real API Secret request: HTTP 403

A separate restricted ServiceAccount, app-restricted in security-lab, was also checked and denied permission to get Secrets. The test used Kubernetes authorization impersonation. The namespace contained no Secret objects at the time of the check; therefore this validates the RBAC permission boundary, not secret retrieval or application-level secret injection.

Status: VALIDATED

### 3. Pod Security Standards (PSS) and Workload Hardening

Namespace security-lab was labeled with:
- pod-security.kubernetes.io/enforce=restricted
- pod-security.kubernetes.io/audit=restricted
- pod-security.kubernetes.io/warn=restricted

Validation results:
- A deliberately non-compliant test Pod was rejected by the restricted policy: PASS.
- The compliant pss-secure-pod was created and reached Running/Ready: PASS.
- runAsNonRoot=true and runAsUser=1000: configured.
- seccompProfile.type=RuntimeDefault: configured.
- allowPrivilegeEscalation=false: configured.
- capabilities.drop=[ALL]: configured.
- readOnlyRootFilesystem=true: configured.
- automountServiceAccountToken=false: configured on the workload Pod.

Status: VALIDATED

Manifest:
- `manifests/pss/pss-secure-pod.yaml`

### 4. Calico Network Security

Deployed Calico CNI v3.33.1 in the kind cluster.

Ingress policies:
- deny-all-ingress
- allow-client-http

Egress policies:
- deny-all-egress
- allow-dns-egress
- allow-https-egress
- allow-web-http-egress

Validation results:
- Calico node readiness: PASS
- Baseline HTTP connectivity: HTTP 200
- Unauthorized ingress: BLOCKED
- Authorized namespace HTTP: HTTP 200
- Default egress: BLOCKED
- DNS-only egress: DNS resolution successful
- Selective HTTPS egress: HTTP/2 200
- Authorized HTTP egress to web Pod: HTTP 200 (Pod IP, Service IP, Service DNS)

The HTTPS allow rule uses an IP-based /32 destination allowlist. It is not an FQDN-based policy.

Status: VALIDATED

### 5. Container Image Vulnerability Scanning

- Trivy v0.77.0 is installed in the lab environment.
- Scan evidence is stored in `evidence/trivy/`.
- `alpine:3.21` (Alpine 3.21.10): 4 findings — 3 HIGH, 1 MEDIUM, 0 CRITICAL.
- Trivy metadata reports `EOSL: true` for Alpine 3.21.10.
- `busybox:1.36`: the JSON report contains no scan Results and no OS metadata. This is not a clean vulnerability result and does not establish that the image is vulnerability-free.

Evidence:
- `evidence/trivy/alpine-3.21.json`
- `evidence/trivy/busybox-1.36.json`

Status: PARTIAL — Alpine vulnerability findings documented; BusyBox vulnerability assessment remains inconclusive.

## Evidence and Test Reports

The evidence directory contains:
- Kubernetes resource governance manifests and test outputs
- RBAC ServiceAccount, Role and RoleBinding manifests
- RBAC authorization and API access test results
- Calico installation manifest
- Ingress and egress NetworkPolicy manifests
- Calico IPPool configuration
- Kubernetes node and pod status snapshots
- NetworkPolicy test report
- SHA-256 checksum files

See:
- `evidence/`
- `evidence/rbac/`
- `evidence/network-policy/`
- `manifests/pss/`

## Security Validation Summary

| Security Domain | Validation |
|---|---|
| ResourceQuota | PASS |
| LimitRange | PASS |
| RBAC least privilege | PASS |
| Restricted PSS enforcement | PASS |
| PSS negative test | PASS — non-compliant Pod rejected |
| Workload security context | PASS |
| Calico CNI | PASS |
| Ingress NetworkPolicy | PASS |
| Egress NetworkPolicy | PASS |
| NetworkPolicy evidence integrity | 14/14 SHA-256 OK |
| Trivy image vulnerability scan | PARTIAL — Alpine: 3 HIGH, 1 MEDIUM; BusyBox: inconclusive, no scan Results |

## Limitations

- All environments are local lab clusters.
- Resource governance and original RBAC tests were performed in Docker Desktop Kubernetes.
- NetworkPolicy enforcement was tested in a single-node kind cluster.
- PSS and workload hardening were tested in the Minikube cluster described above.
- Multi-node networking has not been validated.
- FQDN-based egress policy has not been validated.
- HTTPS egress testing used one resolved external IP.
- The restricted ServiceAccount permission check validates authorization only; no Secret object was present in security-lab during the check.
- Trivy assessment is partial: Alpine 3.21.10 has 4 documented findings and is marked EOSL; the BusyBox report contains no scan Results, so its vulnerability status remains inconclusive.
- Production readiness has not been established.

## Evidence Integrity

NetworkPolicy evidence integrity was verified using:

    cd evidence/network-policy
    sha256sum -c SHA256SUMS

All 14 recorded files passed the checksum verification.

## Project Status

**Application 01: VALIDATED WITH DOCUMENTED LIMITATIONS**

Validated components:
- ResourceQuota
- LimitRange
- RBAC
- Restricted Pod Security Standards
- Workload hardening
- Calico CNI
- Ingress NetworkPolicy
- Egress NetworkPolicy
- Trivy evidence collection for Alpine and BusyBox, with documented assessment limitations

Remaining limitations:
- Alpine 3.21.10 is marked EOSL and has 3 HIGH and 1 MEDIUM findings.
- BusyBox vulnerability assessment is inconclusive because its report contains no scan Results.
- Production readiness has not been established.

## Disclaimer

This is a hands-on Kubernetes security lab project. The results demonstrate the tested configurations and behaviors in the stated environments; they are not a production security audit.
