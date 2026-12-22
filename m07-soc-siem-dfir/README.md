# M07 — SOC, SIEM and Digital Forensics & Incident Response

## Objective
Build and validate a lightweight SOC/SIEM lab using the existing Kubernetes, Grafana Alloy, and Loki environment.

## Architecture
Kubernetes workload logs → Grafana Alloy → Loki Gateway → Loki → LogQL detection queries.

## Lab components
- Existing Loki and Grafana Alloy deployment in the `observability` namespace.
- Isolated `m07-soc-lab` namespace.
- `m07-security-event-simulator` Pod emitting clearly identified synthetic security events.
- Documented LogQL detection rules and validation evidence.

## Validation results
The simulator emitted seven events:
- Five simulated SSH authentication failures.
- One simulated sudo command event.
- One simulated Kubernetes unauthorized-access event (HTTP 403).

Loki returned all seven events in one stream. Three LogQL queries returned 5, 1, and 1 matching events respectively.

Evidence:
- `evidence/loki-query-validation.json`
- `evidence/m07-simulated-events-loki.json`
- `evidence/m07-detection-validation.json`

## Important limitations
- This is a learning lab, not a production SIEM.
- Events are synthetic and do not represent real attacks or real user activity.
- Linux host authentication logs and Kubernetes API audit logs have not been configured or validated as log sources.
- Detection queries were validated against simulator output only.
- The YAML rules are documented detection specifications; they are not deployed native Loki alert rules.
- No automated alert delivery or incident-response orchestration has been demonstrated.

## Conclusion
The lab successfully demonstrated Kubernetes pod log collection through Alloy into Loki and validated three LogQL searches against synthetic security events.


## Phase 2 — SOC Analyst and DFIR Exercises

### N1 Analyst Triage
Three synthetic cases were classified:
- M07-SOC-001: five simulated SSH failures — escalated to N2.
- M07-SOC-002: one simulated sudo event — authorization review.
- M07-SOC-003: one simulated Kubernetes 403 event — escalated to N2.

Record: `incident-reports/m07-n1-triage-cases.json`

### N2 Investigation
The two high-severity simulation cases were reviewed for event correlation, identity, source, and potential impact. No successful login, Secret disclosure, or compromise was evidenced.

Record: `incident-reports/m07-n2-investigation-report.json`

### DFIR Evidence Handling
A SHA-256 evidence manifest was created for five lab artifacts. All five hashes passed integrity verification. A custody record documents local collection and storage; no evidence transfer occurred.

Record: `evidence/chain-of-custody-manifest.json`

### Phase 2 Limitations
These are controlled synthetic exercises, not real incident investigations. No actual host or Kubernetes audit telemetry, forensic disk or memory acquisition, packet capture analysis, production containment, or recovery was performed.
