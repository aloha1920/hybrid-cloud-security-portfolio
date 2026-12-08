# Application 01 — Kubernetes Platform Security & Resource Governance

## Project Overview

This project demonstrates the implementation and validation of
Kubernetes platform security and namespace-level resource governance.

The lab focuses on resource controls, least-privilege access management,
and network traffic isolation using Kubernetes-native security controls
and Calico CNI.

## Objectives

- Enforce namespace-level resource governance.
- Apply CPU and memory constraints using ResourceQuota and LimitRange.
- Implement least-privilege access using Kubernetes RBAC.
- Deploy Calico CNI and enforce ingress and egress NetworkPolicies.
- Validate security controls through practical tests.
- Maintain evidence and SHA-256 integrity checks.

## Lab Architecture

![Application 01 Architecture](architecture/application-01-architecture.png)
The project uses two separate local Kubernetes lab environments.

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

## Security Controls Implemented

### 1. Resource Governance

Implemented:
- Kubernetes Namespace
- ResourceQuota
- LimitRange

ResourceQuota enforces namespace-level limits for CPU, memory,
Pods, Services, ConfigMaps, Secrets and PersistentVolumeClaims.

LimitRange defines minimum and maximum resource constraints
and injects default CPU and memory requests and limits.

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

Status: VALIDATED

### 3. Calico Network Security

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

The HTTPS allow rule uses an IP-based /32 destination allowlist.
It is not an FQDN-based policy.

Status: VALIDATED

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

## Security Validation Summary

| Security Domain | Validation |
|---|---|
| ResourceQuota | PASS |
| LimitRange | PASS |
| RBAC least privilege | PASS |
| Calico CNI | PASS |
| Ingress NetworkPolicy | PASS |
| Egress NetworkPolicy | PASS |
| NetworkPolicy evidence integrity | 14/14 SHA-256 OK |

## Limitations

- Both environments are local lab clusters.
- Resource governance and RBAC were tested in Docker Desktop Kubernetes.
- NetworkPolicy enforcement was tested in a single-node kind cluster.
- Multi-node networking has not been validated.
- FQDN-based egress policy has not been validated.
- HTTPS egress testing used one resolved external IP.
- Production readiness has not been established.

## Evidence Integrity

NetworkPolicy evidence integrity was verified using:

    cd evidence/network-policy
    sha256sum -c SHA256SUMS

All 14 recorded files passed the checksum verification.

## Project Status

**Application 01: IN PROGRESS**

Validated components:
- ResourceQuota
- LimitRange
- RBAC
- Calico CNI
- Ingress NetworkPolicy
- Egress NetworkPolicy

Additional portfolio documentation and final review remain.

## Disclaimer

This is a hands-on Kubernetes security lab project.
The results demonstrate the tested configurations and behaviors
in the stated environments; they are not a production security audit.
