# M11.08 Backup, Disaster Recovery and Cyber Recovery Design

## 1. Objective

Integrate the existing M09 backup, disaster recovery and cyber recovery laboratory into the enterprise hybrid cloud capstone. Reuse the verified backup and restore evidence without modifying existing M04-M08 or M10 resources.

## 2. Backup Architecture

The existing M09 laboratory uses:
- Synthetic test data only.
- GPG symmetric AES-256 encrypted archive.
- SHA-256 archive integrity verification.
- Isolated recovery destination.
- File-content comparison against the original dataset.
- Owner-only read/write permissions for encrypted backup and checksum files.

The current backup is stored locally in WSL. It is not an off-site or immutable enterprise backup architecture.

## 3. Existing Recovery Validation

The recovery validation record confirms:
- Three synthetic source files.
- Encrypted backup archive created successfully.
- GPG symmetric AES-256 encryption.
- SHA-256 integrity check: PASS.
- Three files restored into an isolated recovery directory.
- Restored content comparison using `diff -r`: PASS.
- Backup and checksum permissions restricted to owner read/write.

Restored files:
- application-config.txt
- customer-records.json
- transaction-log.csv

Evidence:
- `m09-cyber-recovery-backup-disaster-recovery/validation/recovery-validation.json`
- `m09-cyber-recovery-backup-disaster-recovery/backup/m09-synthetic-backup.tar.gz.gpg.sha256`
- `m09-cyber-recovery-backup-disaster-recovery/recovery/recovery-runbook.md`
- `m09-cyber-recovery-backup-disaster-recovery/architecture/backup-and-recovery-policy.md`

## 4. Recovery Objectives

| Objective | Documented target | Validation status |
|---|---|---|
| Recovery Point Objective (RPO) | 24 hours | Target only; not measured |
| Recovery Time Objective (RTO) | 4 hours | Target only; not measured |
| Retention | 7 daily and 4 weekly recovery points | Policy design; rotation not implemented |

The existing restore test proves file recovery and content integrity. It does not prove that the RPO or RTO targets can be achieved.

## 5. Enterprise Backup Strategy

Proposed enterprise controls:
- Classify data by sensitivity and recovery priority.
- Encrypt backups in transit and at rest.
- Separate backup administration from production administration.
- Maintain isolated backup credentials and access controls.
- Maintain an off-site copy and an immutable or deletion-protected recovery copy.
- Monitor backup job completion and integrity verification.
- Apply documented retention and secure disposal policies.
- Periodically test restoration in an isolated environment.

These are proposed enterprise controls and are not claimed as implemented by the local M09 lab.

## 6. Disaster Recovery and Cyber Recovery Procedure

Proposed recovery lifecycle:
1. Declare the incident and identify affected services and data.
2. Confirm authorization and recovery priorities.
3. Preserve relevant incident evidence.
4. Isolate compromised systems and prevent reinfection.
5. Select a trusted backup point and verify its checksum.
6. Restore into an isolated recovery environment.
7. Scan and validate restored data and system configuration.
8. Obtain security approval before reconnecting recovered services.
9. Monitor restored services and document recovery results.
10. Conduct a post-recovery review and update the runbook.

## 7. Ransomware Resilience

Recommended controls:
- Immutable or offline recovery copies.
- Separate backup identities and administrative boundaries.
- Multi-factor authentication for backup administration.
- Alerting for backup deletion, retention changes and unusual access.
- Regular restore tests and integrity checks.
- Clean recovery environments and malware validation before reconnection.

No ransomware simulation, immutable-storage test or production recovery exercise was performed in M09.

## 8. Current Limitations

- Backup is stored locally in WSL.
- No off-site or immutable copy exists.
- RPO and RTO targets were not measured.
- Automated scheduling and retention rotation were not implemented.
- Host or storage loss resilience was not tested.
- The dataset is synthetic and contains no production information.
- The successful restore test does not demonstrate enterprise-wide disaster recovery.

## 9. Acceptance Criteria

- Existing encrypted backup and checksum results are documented.
- Isolated restore and three-file content comparison are recorded as PASS.
- RPO and RTO are identified as unmeasured targets.
- Off-site, immutable and retention controls are addressed as gaps.
- Ransomware recovery procedure is defined.
- Recovery approval and evidence preservation are included.
- Existing module resources remain unchanged.
