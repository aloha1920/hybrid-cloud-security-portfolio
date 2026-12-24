# M08 — NetworkPolicy Enforcement Validation Report

**Project:** Hybrid Cloud & Security Architect Portfolio

**Phase:** Phase 2 — Security Remediation & Validation

**Validation date:** 23 December 2026

**Environment:** Isolated Minikube profile `m08-netpol-test`

**Namespace:** `m08-netpol-lab`

**CNI:** Calico v3.33.1

**Kubernetes:** v1.37.0


## 1. Executive Summary

NetworkPolicy enforcement was tested in an isolated Minikube cluster using Calico.

The validation covered:
- DNS resolution and baseline HTTP connectivity.
- Default-deny ingress behavior.
- Explicit HTTP ingress allowance for authorized clients.
- Ingress restriction for clients without the authorized label.

The observed results are consistent with successful Calico NetworkPolicy enforcement for the tested ingress scenarios.

This validation is limited to the isolated test environment. It does not constitute production certification or comprehensive network security assurance.

## 2. Test Environment

| Component | Configuration |
|---|---|
| Minikube profile | `m08-netpol-test` |
| Driver | Docker |
| Kubernetes | v1.37.0 |
| Node | `m08-netpol-test` |
| CNI | Calico v3.33.1 |
| Namespace | `m08-netpol-lab` |
| Server image | `nginx:1.27-alpine` |
| Test client image | `busybox:1.36` |
| Server Service | `netpol-server` |
| Service IP | `10.99.119.25:80` |

The existing Minikube profile and protected workloads were not used for these tests.

## 3. NetworkPolicy Configuration

### 3.1 Default-deny ingress

Policy: `netpol-server-default-deny`

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: netpol-server-default-deny
  namespace: m08-netpol-lab
spec:
  podSelector:
    matchLabels:
      app: netpol-server
  policyTypes:
    - Ingress
```

This policy selects server pods with label `app=netpol-server` and isolates them for ingress traffic. It does not affect egress.

### 3.2 Authorized-client ingress allowance

Policy: `netpol-server-allow-client`

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: netpol-server-allow-client
  namespace: m08-netpol-lab
spec:
  podSelector:
    matchLabels:
      app: netpol-server
  policyTypes:
    - Ingress
  ingress:
    - from:
        - podSelector:
            matchLabels:
              app: netpol-client
      ports:
        - protocol: TCP
          port: 80
```

This policy allows TCP port 80 ingress from pods in the same namespace carrying the label `app=netpol-client`.

Kubernetes NetworkPolicies are additive: the explicit allow rule permits the selected traffic while other ingress traffic remains denied by the combined policy set.

## 4. Validation Results

| Test | Observed result | Status |
|---|---|---|
| CoreDNS availability | 2 CoreDNS pods Running | PASS |
| DNS Service | `kube-dns` Service and endpoints present | PASS |
| Baseline DNS/HTTP | Job completed; exit code 0 | PASS |
| Baseline HTTP by Service IP | Job completed successfully | PASS |
| Default-deny ingress | HTTP request timed out; exit code 1 | PASS* |
| Authorized client | Job Complete; exit code 0 | PASS |
| Unauthorized client | HTTP request timed out; exit code 1 | PASS* |

`PASS*` indicates that the observed timeout is consistent with the intended NetworkPolicy denial. The test did not independently capture a packet-level drop or Calico flow-log event.

### 4.1 Baseline

Before applying NetworkPolicies, the HTTP request to the server Service succeeded.

The DNS baseline Job `baseline-dns-v2` completed successfully and returned exit code `0`.

### 4.2 Default-deny test

After applying `netpol-server-default-deny`, the test client attempted an HTTP request to:

`http://10.99.119.25:80`

Observed container log:

```text
wget: download timed out
```

Exit code: `1`.

This result is consistent with ingress traffic being denied.

### 4.3 Authorized-client test

After applying `netpol-server-allow-client`, a Job labelled `app=netpol-client` attempted HTTP access to the server.

Observed result:
- Job: `netpol-allow-test`
- Status: `Complete`
- Exit code: `0`

This confirms successful HTTP access for the authorized client under the tested policy configuration.

### 4.4 Unauthorized-client test

A separate Job labelled `app=unauthorized-client` attempted HTTP access to the same Service.

Observed container log:

```text
wget: download timed out
```

Exit code: `1`.

This result is consistent with the allow policy restricting ingress to the authorized client label.

## 5. Evidence Summary

The following command outputs were observed during validation:

- CoreDNS pods and `kube-dns` Service/endpoints.
- NetworkPolicy descriptions and policy listing.
- Baseline Job completion and exit code.
- Default-deny test Pod state, exit code and container log.
- Authorized-client Job completion and exit code.
- Unauthorized-client Job state, exit code and container log.

The test workloads and policies remain in the isolated namespace as validation artifacts at the time of this report.

## 6. Egress NetworkPolicy Validation

Additional egress tests were conducted in the isolated `m08-netpol-test`
cluster using Calico v3.33.1 and Kubernetes v1.37.0, in namespace
`m08-netpol-lab`.

### Baseline connectivity

- DNS resolution to `netpol-server.m08-netpol-lab.svc.cluster.local`
  succeeded and returned `10.99.119.25`.
- HTTP access to the server Service on TCP/80 succeeded.
- Job: `netpol-egress-baseline-v2` completed successfully.

### Default-deny egress

A NetworkPolicy selecting `app=netpol-egress-client` with Egress policy
type and no egress rules was applied.

- DNS query timed out: `DNS DENY OBSERVED`.
- HTTP request timed out: `HTTP DENY OBSERVED`.
- Job: `netpol-egress-deny-test` completed successfully.

### Restricted egress allowlist

An additional policy allowed:
- DNS to CoreDNS pods in `kube-system` on UDP/53 and TCP/53.
- HTTP to `app=netpol-server` pods in the same namespace on TCP/80.

Observed results:
- `DNS ALLOW PASS`
- `HTTP ALLOW PASS`
- `EGRESS ALLOWLIST PASS`
- Job: `netpol-egress-allow-test` completed successfully.

The exported NetworkPolicy configuration is retained at
`evidence/m08/m08-egress-networkpolicies.yaml`.

SHA256:
`5e3d48b99809c101970ff9be5c2fac7a9b9b9df47c95d109d9e35f355876181e`

These results demonstrate enforcement for the tested DNS and HTTP flows
in the isolated single-node Calico environment. They do not establish
enforcement for all egress protocols or destinations.

## 7. Cross-Namespace Ingress Validation

Additional cross-namespace ingress tests were conducted in the isolated
`m08-netpol-test` cluster using Calico v3.33.1 and Kubernetes v1.37.0.

The test client namespace was `m08-netpol-cross-test`, with the label
`purpose=m08-cross-namespace-validation`. The server was the
`netpol-server` workload in `m08-netpol-lab`.

The NetworkPolicy `netpol-server-allow-cross-namespace-client` permits
TCP/80 ingress only from Pods matching `app=cross-namespace-client`
in a namespace matching the stated namespace label. The namespace
selector and pod selector are combined in the same `from` item.

### Authorized cross-namespace client

- Job: `cross-namespace-allow-test-v2`.
- Pod label: `app=cross-namespace-client`.
- DNS resolved `netpol-server.m08-netpol-lab.svc.cluster.local`
  to `10.99.119.25`.
- HTTP returned the NGINX welcome page.
- Log result: `CROSS-NAMESPACE ALLOW PASS`.

### Unauthorized cross-namespace client

- Job: `cross-namespace-deny-test`.
- Pod label: `app=unauthorized-client`.
- HTTP request timed out.
- Log result: `CROSS-NAMESPACE DENY OBSERVED`.

The earlier `cross-namespace-allow-test` Job used a different Pod label
and is not treated as a valid authorized-client test. The corrected
`cross-namespace-allow-test-v2` Job matched the policy selector and passed.

Evidence is retained under
`evidence/m08/cross-namespace/`, including the NetworkPolicy export,
Job definitions/status, Pod labels, and authorized/unauthorized test logs.
The `SHA256SUMS` manifest verification returned `OK` for all five evidence
files.

These results demonstrate the tested cross-namespace ingress allow and
deny behavior in the isolated single-node Calico environment. The timeout
observation is consistent with policy denial but is not packet-level proof.

## 8. Cross-Namespace Egress Validation

Additional cross-namespace egress tests were conducted in the isolated
`m08-netpol-test` cluster using Calico v3.33.1 and Kubernetes v1.37.0.

The client was located in `m08-netpol-cross-test`, and the destination
was the `netpol-server` Service in `m08-netpol-lab`.

The `cross-namespace-client-egress-deny` policy selected the test client
and denied all egress traffic. The test observed DNS and HTTP timeouts,
recorded as `DNS DENY OBSERVED` and `HTTP DENY OBSERVED`.

The `cross-namespace-client-egress-allow` policy added narrowly scoped
exceptions for:
- UDP/TCP port 53 to CoreDNS Pods in `kube-system`.
- TCP port 80 to Pods labelled `app=netpol-server` in `m08-netpol-lab`.

The authorized test successfully resolved the cross-namespace Service
name and retrieved the HTTP endpoint. The log recorded
`DNS ALLOW PASS`, `HTTP ALLOW PASS`, and
`CROSS-NAMESPACE EGRESS ALLOW PASS`.

Evidence is retained in:
`evidence/m08/cross-namespace-egress/`

The evidence directory includes the policy and Job exports, client Pod
details, DENY and ALLOW logs, and a SHA256 manifest. All five evidence
files passed checksum verification.

These results demonstrate the tested cross-namespace DNS and HTTP egress
flows in the isolated single-node Calico environment. Timeout observations
are consistent with policy denial but are not packet-level proof.

## 9. Multi-Node Ingress Validation

Multi-node validation was performed in the isolated `m08-netpol-test`
Minikube profile using Calico v3.33.1 and Kubernetes v1.37.0.

The test topology placed the client on the control-plane node
(`m08-netpol-test`, Pod IP `10.244.0.x`) and the NGINX server on the
worker node (`m08-netpol-test-m02`, Pod IP `10.244.0.194`).

The following scenarios were validated:

1. Baseline cross-node HTTP connectivity succeeded.
2. Default-deny ingress policy caused the cross-node HTTP request to
   time out; the test recorded `MULTINODE DENY OBSERVED`.
3. Restricted ingress allowance for Pods labelled
   `app=multinode-client` on TCP port 80 succeeded; the test recorded
   `MULTINODE ALLOW PASS`.
4. An unauthorized client labelled `app=unauthorized-client` was
   denied; the test recorded `MULTINODE UNAUTHORIZED DENY OBSERVED`.

All four Jobs completed successfully (`Complete 1/1`).

Evidence is retained in:
`evidence/m08/multi-node-ingress/`

The evidence directory contains the exported NetworkPolicies, Job
definitions, Pod placement, four test logs and a SHA256 manifest.
All seven evidence files passed checksum verification.

These results demonstrate the tested cross-node ingress allow and
deny scenarios in the isolated two-node Calico environment. Timeout
observations are consistent with policy denial but are not packet-level
proof of the precise drop mechanism.

## 10. Multi-Node Egress Validation

Multi-node egress validation was performed in the isolated
`m08-netpol-test` Minikube profile using Calico v3.33.1 and
Kubernetes v1.37.0.

The egress test client was scheduled on the control-plane node
(`m08-netpol-test`), while the NGINX server was scheduled on the
worker node (`m08-netpol-test-m02`).

The following scenarios were validated:

1. Baseline DNS resolution and cross-node HTTP connectivity succeeded.
2. Default-deny egress caused DNS resolution to time out.
3. Default-deny egress caused direct HTTP connectivity to time out.
4. A restricted egress allowlist permitted DNS to CoreDNS on UDP/TCP
   port 53 and HTTP to the NGINX server on TCP port 80.
5. DNS resolution and cross-node HTTP access succeeded after the
   restricted allowlist was applied.

The baseline, deny and allow Jobs completed successfully (`Complete 1/1`).
The deny observations are consistent with NetworkPolicy enforcement,
but are not packet-level proof of the precise drop mechanism.

Evidence is retained in:
`evidence/m08/multi-node-egress/`

The evidence directory contains Job exports, NetworkPolicy exports,
Pod placement, three test logs and a SHA256 manifest.
All six evidence files passed checksum verification.

## 11. Limitations and Residual Risks

The following areas remain unvalidated:

1. Additional cross-namespace egress protocols and destinations.
2. UDP and non-HTTP application traffic beyond the DNS tests.
3. External network ingress and egress.
4. Additional multi-node egress protocols and destinations beyond the tested DNS and HTTP flows.
5. Long-duration policy behavior and resilience.
6. Production cluster behavior and operational monitoring.
7. Packet-level evidence or independent Calico flow-log confirmation.

The timeout results are consistent with NetworkPolicy enforcement, but do
not independently prove the precise packet-drop mechanism.

## 12. Conclusion

The isolated M08 validation demonstrated:

- Working Calico CNI installation.
- Working CoreDNS and baseline Service connectivity.
- Default-deny ingress behavior consistent with policy enforcement.
- Successful HTTP access for the explicitly authorized same-namespace client.
- Failed HTTP access for a client without the authorized label.
- Default-deny egress behavior observed for DNS and HTTP tests.
- Successful DNS resolution and HTTP access through the restricted egress allowlist.
- Successful cross-namespace HTTP access for the authorized Pod and
  observed denial for the unauthorized Pod.
- Cross-namespace egress default-deny behavior observed for DNS and HTTP.
- Cross-namespace DNS and HTTP access succeeded through the restricted
  egress allowlist.
- Multi-node baseline HTTP connectivity succeeded between Pods on
  separate nodes.
- Multi-node default-deny ingress and unauthorized-client denial were
  observed; restricted authorized-client HTTP access succeeded.
- Multi-node egress default-deny observations were recorded for DNS
  and HTTP; the restricted DNS and HTTP allowlist restored connectivity.

**Overall assessment:** The tested same-namespace and cross-namespace
ingress and selected egress scenarios passed in the isolated single-node
environment. The tested multi-node ingress and selected DNS/HTTP egress scenarios
also passed in the isolated two-node Minikube environment.

This report records lab validation evidence only. It does not claim that
all network security controls have been tested or that the configuration
is production-certified.

## 13. Safety and Scope

All validation workloads and NetworkPolicies were created in the
isolated `m08-netpol-test` Minikube profile, across the
`m08-netpol-lab`, `m08-netpol-cross-test`, and
`m08-multinode-test` namespaces.

No production deployment was performed as part of this validation. The
existing protected Minikube profile and unrelated workloads were outside
the intended test scope.
