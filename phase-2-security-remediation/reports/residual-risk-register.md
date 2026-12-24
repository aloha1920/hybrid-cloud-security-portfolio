# Phase 2 – Residual Risk Register

**Project:** Hybrid Cloud & Security Architect Portfolio M01–M11  
**Review date:** 2026-12-22  
**Review scope:** Evidence consolidation and residual-risk assessment  
**Environment:** Local labs, WSL2, Docker and Kubernetes test environments  
**Overall status:** Open – remediation and validation remain in progress

---

## 1. Purpose and assessment principles

This register documents known limitations, residual risks and validation gaps
identified during the Phase 2 evidence review.

A successful local test does not automatically demonstrate production security.
Architecture documentation does not establish implementation.
A checksum verifies file integrity against its recorded digest, not the
authenticity of the original evidence.

No production deployment or modification of protected resources is authorized
by this review.

## 2. Residual risk register

| ID | Module | Evidence / current result | Residual risk or limitation | Priority | Status |
|---|---|---|---|---|---|
| RR-01 | M01 | Terraform formatting, validation, plan and state backup checks passed. | Latest GitHub Actions execution has not been independently verified. State backup verification does not demonstrate full infrastructure recovery. | P2 | Open |
| RR-02 | M02 | Terraform fmt, init, validate and plan passed. Plan indicated 21 additions, 0 changes and 0 destructions. | No Terraform apply was performed. No live AWS VPC or subnet deployment was validated. | P2 | Open |
| RR-03 | M03 | Main evidence manifest 31/31 checksums passed; Network Policy manifest 14/14 passed. | Alpine 3.21.10 report records EOSL and vulnerabilities. BusyBox scan has no scan Results and is inconclusive. | P2 | Open |
| RR-04 | M04 | Prometheus, Loki and Grafana validation artifacts are present. | Retention, alert delivery and resilience have not been established by the reviewed evidence. | P3 | Needs review |
| RR-05 | M05 | Container scan reports for application and Mosquitto images are present. | Remaining vulnerabilities and remediation status require explicit review. | P2 | Open |
| RR-06 | M06 | Image scan reports and CycloneDX SBOM are present. | Image provenance and remediation of remaining vulnerabilities require further validation. | P2 | Open |
| RR-07 | M07 | Synthetic detection tests and chain-of-custody manifest are present. | Synthetic events do not establish production detection effectiveness. Hashes establish integrity since manifest creation, not source authenticity or a complete chain of custody. | P2 | Open |
| RR-08 | M08 | RBAC tests passed 6/6 and four NetworkPolicy client-side dry-run checks passed. Isolated single-node validation using Calico v3.33.1 and Kubernetes v1.37.0 demonstrated same-namespace ingress/egress and cross-namespace ingress/egress DNS/HTTP allow/deny behavior. Isolated two-node validation demonstrated cross-node ingress baseline, default-deny, restricted allow and unauthorized-client denial, plus egress DNS/HTTP baseline, default-deny observations and restricted allowlist success. Evidence: `m08-networkpolicy-enforcement-validation.md`, `evidence/m08/m08-egress-networkpolicies.yaml`, `evidence/m08/cross-namespace/`, `evidence/m08/cross-namespace-egress/`, `evidence/m08/multi-node-ingress/`, and `evidence/m08/multi-node-egress/`, with SHA256 manifests. | Additional egress protocols/destinations, packet-level evidence, long-duration resilience and production validation remain outstanding. Timeout observations are consistent with policy denial but do not independently prove the packet-drop mechanism. | P1 | Open |
| RR-09 | M09 | Original backup retained unchanged. A new GPG AES-256 backup was successfully decrypted and restored; three synthetic files matched the source, SHA256 verification passed, and archive/checksum permissions are 0600. | The original archive failed decryption with the available credential. Backup remains local to WSL; offsite and immutable storage, automated retention and host-loss recovery are not established. RPO 24h and RTO 4h remain unmeasured. | P1 | Open |
| RR-10 | M10 | Anonymous MQTT connection was rejected. Dedicated isolated-broker identities authenticated successfully. Telemetry delivery, device-admin config read/write, telemetry read, and unauthorized topic publish denial were evidenced by client results and broker logs. TLS CA/hostname validation, incorrect-CA and incorrect-hostname rejection, TLS 1.2 and observed TLS 1.3, MQTT-over-TLS telemetry delivery, and unauthorized config publish denial were validated. Evidence: `m10-ot-ics-iot-mobile-security/validation/m10-final-validation.json`, `validation/mqtt-isolated-tls-acl-test-evidence.md`, and `iot-mqtt/mqtt-security-assessment.md`. The pre-existing broker was not modified. | Results apply only to the isolated test broker. Monitoring subscriber config SUBACK succeeded but config delivery was not observed; subscription denial is not proven. Container root filesystem remains writable, capability dropping and resource limits are not configured. No live OT/ICS or mobile application testing, production deployment, or independent certification was performed. | P1 | Open |
| RR-11 | M11 | Enterprise architecture and security design documentation are present. | Integrated design documentation does not establish a deployed or production-certified environment. | P3 | Open |

## 3. Prioritized remediation actions

### P1 – High priority

- **RR-08 / M08:** Same-namespace ingress, selected DNS/HTTP egress,
  cross-namespace ingress and egress DNS/HTTP allow/deny flows were
  validated in an explicitly approved isolated single-node Calico test
  cluster. Multi-node ingress allow/deny and selected DNS/HTTP egress
  baseline, default-deny and restricted allowlist scenarios were also
  validated in the isolated two-node cluster. Retain the report and
  evidence. Perform additional protocol/destination tests before
  considering closure. Packet-level proof and production enforcement
  remain outside the validated scope.
- **RR-09 / M09:** Define an approved offsite or immutable backup target.
  Conduct a controlled recovery exercise and measure actual RPO and RTO.
- **RR-10 / M10:** Retain the isolated MQTT authentication, ACL and TLS
  validation evidence. Evaluate read-only root filesystem, capability
  dropping and resource limits in a separate test instance. Plan separate
  OT/ICS and mobile assessments. Keep RR-10 open until remaining scope and
  acceptance criteria are addressed.

### P2 – Medium priority

- **RR-01 / M01:** Verify the latest GitHub Actions run and document the
  limits of the state recovery exercise.
- **RR-02 / M02:** Keep the no-apply limitation explicit. Any AWS deployment
  requires separate authorization and a reviewed change plan.
- **RR-03 / M03:** Review the Alpine findings and resolve the inconclusive
  BusyBox scan with a valid scan result.
- **RR-05 / M05:** Review image findings, identify remediation or accepted
  exceptions, and retain updated scan evidence.
- **RR-06 / M06:** Document image provenance and vulnerability disposition.
- **RR-07 / M07:** Improve evidence source identification, timestamps,
  custody records and integrity verification.

### P3 – Documentation and assurance

- **RR-04 / M04:** Review monitoring retention, alert delivery and resilience
  evidence.
- **RR-11 / M11:** Maintain a clear distinction between architecture design,
  lab validation and production implementation.

## 4. Evidence integrity verification

The following checksum verification results were recorded:

| Evidence set | Result |
|---|---:|
| M03 main evidence manifest | 31/31 PASS |
| M03 Network Policy manifest | 14/14 PASS |
| Total recorded artifacts | 45/45 PASS |

These results confirm that the checked files match the digests recorded in
their respective manifests. They do not independently prove source authenticity.

## 5. Scope and safety constraints

- No production deployment is claimed.
- No protected Docker containers, Kubernetes clusters or observability/SIEM
  resources are to be modified as part of this documentation review.
- No destructive cleanup or resource deletion is authorized.
- Any future infrastructure change requires explicit authorization,
  impact assessment and a reviewed execution plan.

## 6. Closure criteria

A risk may be marked **Verified** only when:

1. The remediation has been implemented in an approved environment.
2. The acceptance test has been executed and passed.
3. Evidence has been retained and its integrity checked.
4. Remaining limitations and exceptions have been documented.
5. The result has been reviewed.

Until these criteria are met, the risk remains Open or In Progress.

---

**Review conclusion:** This register consolidates known evidence and validation
gaps for M01–M11. It is a working remediation document, not a production
security certification or formal independent audit.
