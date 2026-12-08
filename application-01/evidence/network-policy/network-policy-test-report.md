# Kubernetes NetworkPolicy Enforcement Test Report

## 1. Objective

Validate Calico CNI installation and Kubernetes NetworkPolicy enforcement
in the kind cluster, including ingress and egress controls.

## 2. Environment

- Cluster: kind-netpol-lab
- Kubernetes: v1.36.1
- Container runtime: containerd 2.3.1
- CNI: Calico v3.33.1
- Pod CIDR / Calico IPPool: 192.168.0.0/16
- IPPool mode: IPIP Always, VXLAN Never
- NAT outgoing: enabled

## 3. Workloads

- Application namespace: netpol-test
- Client namespace: netpol-client
- Unauthorized client namespace: default
- Application pod: web (nginx:1.27)
- Application Service: web, TCP/80
- Authorized test pod: client
- Unauthorized test pod: outsider

## 4. Test Results

| Test | Expected result | Observed result | Status |
|---|---|---|---|
| Calico node readiness | Ready | Ready | PASS |
| Calico node pod | Running | 1/1 Running | PASS |
| Calico controllers | Running | 1/1 Running | PASS |
| Baseline ingress connectivity | HTTP 200 | HTTP 200 | PASS |
| Deny-all ingress | Connection blocked | HTTP 000, timeout | PASS |
| Authorized namespace HTTP | HTTP 200 | HTTP 200 | PASS |
| Unauthorized namespace HTTP | Connection blocked | HTTP 000, timeout | PASS |
| Baseline DNS egress | DNS resolution succeeds | kubernetes.default resolved to 10.96.0.1 | PASS |
| Baseline HTTPS egress | HTTPS succeeds | HTTP/2 200 | PASS |
| Deny-all egress | DNS and HTTPS blocked | DNS timeout; HTTPS failed | PASS |
| DNS-only egress | DNS succeeds; HTTPS blocked | DNS resolved; HTTPS timed out | PASS |
| Authorized HTTPS egress | HTTPS succeeds to allowed IP on TCP/443 | HTTP/2 200 using 104.20.23.154 | PASS |

## 5. Security Policies

### deny-all-ingress

Applies to all pods in netpol-test and denies ingress
unless another NetworkPolicy allows matching traffic.

### allow-client-http

Allows TCP port 80 ingress to pods labeled app=web
from namespaces labeled purpose=network-policy-client.

### deny-all-egress

Applies to all pods in netpol-client and denies egress
unless another NetworkPolicy allows matching traffic.

### allow-dns-egress

Allows UDP and TCP port 53 egress to CoreDNS pods
in the kube-system namespace.

### allow-https-egress

Allows TCP port 443 egress to 104.20.23.154/32.
This is an IP-based allow rule, not an FQDN-based rule.

## 6. Security Conclusion

The observed tests demonstrate that:

- Calico CNI initialized successfully.
- The Kubernetes node reached Ready state.
- Cross-namespace connectivity worked before policy enforcement.
- Default ingress isolation blocked unauthorized traffic.
- The explicitly authorized namespace regained HTTP access.
- A client in the default namespace remained blocked.
- Default egress isolation blocked DNS and HTTPS traffic.
- The DNS-specific egress rule restored DNS resolution.
- HTTPS remained blocked until an explicit TCP/443 IP-based rule was added.
- HTTPS access to the allowed IP succeeded.

These results validate the tested ingress and egress controls
in this lab environment. They do not establish production readiness
or validate every possible network path, protocol, egress rule,
or threat scenario.

## 7. Evidence

- calico.yaml
- deny-all-ingress.yaml
- allow-client-http.yaml
- deny-all-egress.yaml
- allow-dns-egress.yaml
- allow-https-egress.yaml
- nodes.txt
- pods.txt
- networkpolicies.yaml
- ippools.yaml
- SHA256SUMS

## 8. Limitations

- Single-node kind lab cluster.
- Ingress test scope limited to HTTP TCP/80.
- HTTPS egress test used one resolved external IP (/32).
- The external DNS response may change; the IP-based allow rule
  may need updating when the destination IP changes.
- No FQDN-based egress policy validation.
- No multi-node or broader external-network validation was performed.
