# NetworkPolicy Evidence Package

## Application
Kubernetes Platform Security & Resource Governance

## Lab Environment
- Cluster context: kind-netpol-lab
- Kubernetes: v1.36.1
- Calico: v3.33.1
- Test date: 2026-12-08

## Evidence Files

| File | Purpose |
|---|---|
| calico.yaml | Calico installation manifest |
| deny-all-ingress.yaml | Default ingress deny policy |
| allow-client-http.yaml | Authorized HTTP ingress policy |
| deny-all-egress.yaml | Default egress deny policy |
| allow-dns-egress.yaml | DNS-only egress policy |
| allow-https-egress.yaml | HTTPS egress allowlist for one IP |
| nodes.txt | Kubernetes node status |
| pods.txt | Cluster pod status |
| networkpolicies.yaml | Applied NetworkPolicies |
| ippools.yaml | Calico IPPool configuration |
| network-policy-test-report.md | Ingress and egress test results |
| SHA256SUMS | Evidence integrity checksums |

## Verification

Run:

sha256sum -c SHA256SUMS

## Validation Scope

Validated:
- Calico CNI readiness
- Baseline HTTP connectivity
- Deny-by-default ingress
- Namespace-based selective HTTP access
- Unauthorized namespace isolation
- Deny-by-default egress
- DNS-only egress access
- Selective HTTPS egress to an explicitly allowed IP

Not yet validated:
- Multi-node networking
- Broader external network paths
- FQDN-based egress policy
- Production readiness

## Important Limitation

The HTTPS egress rule uses an IP-based /32 allowlist.
The destination IP may change, requiring policy maintenance.

## Additional HTTP Egress Evidence

| File | Purpose |
|---|---|
| allow-web-http-egress.yaml | Allows TCP/80 egress to the web Pod in netpol-test |
| http-connectivity-test-report.md | Records HTTP connectivity results before and after remediation |

## Additional Validation

Validated on 2026-12-08:
- Client to Web Pod IP: HTTP 200
- Client to Web Service ClusterIP: HTTP 200
- Client to Web Service DNS name: HTTP 200
- HTTP egress restricted to namespace netpol-test and Pod selector app=web
- Default-deny egress retained

The HTTP remediation adds a targeted egress permission.
The existing ingress policy allow-client-http remains required
to permit the corresponding inbound traffic.

## Updated Evidence Integrity

The SHA256SUMS manifest contains 14 evidence entries.
All 14 entries passed SHA-256 verification.
