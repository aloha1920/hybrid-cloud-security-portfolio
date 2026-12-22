# M11.07 SOC, SIEM and Incident Response Integration Design

## 1. Objective

Integrate the existing M07 SOC, SIEM and DFIR laboratory into the enterprise hybrid cloud security capstone. Reuse M07 detection, triage, investigation and evidence-integrity results without modifying existing SOC or observability services.

## 2. SOC/SIEM Architecture

The existing laboratory data flow is:

Kubernetes workload logs -> Grafana Alloy -> Loki Gateway -> Loki -> LogQL detection queries.

The M07 lab uses:
- Existing Grafana Alloy and Loki in the observability namespace.
- An isolated m07-soc-lab namespace.
- A synthetic security-event simulator.
- Documented LogQL detection rules.
- N1 triage and N2 investigation records.
- SHA-256 evidence integrity manifest.

This is a learning laboratory, not a production SIEM deployment.

## 3. Detection and Validation Results

The simulator emitted seven synthetic events:
- Five simulated SSH authentication failures.
- One simulated sudo command event.
- One simulated Kubernetes unauthorized-access event (HTTP 403).

Loki returned all seven events in one stream.

Three LogQL queries returned:
- SSH authentication failures: 5 matching events.
- Sudo event: 1 matching event.
- Kubernetes unauthorized-access event: 1 matching event.

Detection queries were validated against simulator output only. The YAML rules are documented detection specifications and are not deployed native Loki alert rules.

## 4. Analyst Triage and Investigation

### N1 Triage

Three synthetic cases were classified:
- M07-SOC-001: five simulated SSH failures; escalated to N2.
- M07-SOC-002: one simulated sudo event; authorization review.
- M07-SOC-003: one simulated Kubernetes 403 event; escalated to N2.

### N2 Investigation

Two high-severity simulation cases were reviewed for event correlation, identity, source and potential impact.

The investigation evidence did not establish:
- A successful login.
- Secret disclosure.
- System compromise.

These findings apply only to the synthetic laboratory events and do not establish the security status of production systems.

## 5. DFIR Evidence Handling

A SHA-256 evidence manifest covers five laboratory artifacts. All five hashes passed integrity verification.

A custody record documents local collection and storage. No evidence transfer occurred.

Existing evidence:
- `m07-soc-siem-dfir/evidence/chain-of-custody-manifest.json`
- `m07-soc-siem-dfir/evidence/m07-simulated-events-loki.json`
- `m07-soc-siem-dfir/evidence/loki-query-validation.json`
- `m07-soc-siem-dfir/evidence/m07-detection-validation.json`
- `m07-soc-siem-dfir/incident-reports/m07-n1-triage-cases.json`
- `m07-soc-siem-dfir/incident-reports/m07-n2-investigation-report.json`

## 6. Enterprise Incident Response Lifecycle

The proposed enterprise lifecycle is:

1. Preparation: define roles, escalation paths, logging requirements and evidence-handling procedures.
2. Detection: collect and correlate identity, endpoint, Kubernetes, network and cloud security events.
3. Analysis: validate alerts, identify affected assets and identities, and assess scope and impact.
4. Containment: isolate affected workloads or revoke compromised credentials under approved procedures.
5. Eradication: remove the confirmed cause and remediate affected configurations or workloads.
6. Recovery: restore trusted services and verify security controls.
7. Lessons learned: document root cause, evidence, response performance and corrective actions.

Containment, eradication and recovery actions require authorization and must preserve evidence.

## 7. Recommended Enterprise Detection Coverage

Proposed detection areas:
- Repeated authentication failures and suspicious login patterns.
- Privilege escalation and privileged command execution.
- Kubernetes unauthorized API requests.
- RBAC, ServiceAccount and permission changes.
- Unexpected workload or container behavior.
- Network-policy and security-boundary changes.
- Cloud IAM and infrastructure configuration changes.
- Backup deletion, tampering or unusual recovery activity.
- OT/IoT access anomalies where telemetry is available.

These are recommended coverage areas, not claims of implemented or tested detections.

## 8. Monitoring and Escalation Integration

Forward relevant security events to the SOC/SIEM from approved sources:
- Kubernetes workload logs through Alloy.
- Kubernetes API audit logs.
- Linux host authentication and security logs.
- Cloud identity and control-plane audit logs.
- Network and security appliance logs.
- OT/IoT monitoring sources where approved and supported.

Use severity-based triage, documented ownership, evidence preservation and controlled escalation. Production telemetry integration and automated notification delivery remain unverified.

## 9. Current Limitations

- Events are synthetic and do not represent real attacks or real user activity.
- Linux host authentication logs are not configured or validated as sources.
- Kubernetes API audit logs are not configured or validated as sources.
- Detection queries were validated against simulator output only.
- YAML detection rules are not deployed native Loki alert rules.
- Automated alert delivery and incident-response orchestration have not been demonstrated.
- No forensic disk or memory acquisition was performed.
- No packet capture analysis or production containment was performed.
- No evidence transfer occurred.
- No actual production incident investigation is claimed.

## 10. Acceptance Criteria

- Existing SOC/SIEM architecture and event flow are documented.
- Seven synthetic events and three query results are recorded.
- N1 and N2 exercise outcomes are documented.
- Evidence integrity verification is recorded as 5/5 PASS.
- Enterprise incident-response lifecycle is defined.
- Production telemetry and automation gaps are explicit.
- Synthetic laboratory results are not represented as production security assurance.
- Existing M07 services and resources remain unchanged.
