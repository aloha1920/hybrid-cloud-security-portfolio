# M09 — Cyber Recovery, Backup & Disaster Recovery

## Objective
Design, implement, and validate a secure backup and recovery workflow in an isolated local lab.

## Lab objectives
- Define backup, retention, RPO, and RTO requirements.
- Create encrypted backups of synthetic test data.
- Verify backup integrity using SHA-256 checksums.
- Restore data into an isolated recovery directory.
- Validate restored data against the original test data.
- Document recovery results, risks, and limitations.

## Recovery objectives
- Target RPO: 24 hours (lab objective).
- Target RTO: 4 hours (lab objective).
- Retention: 7 daily and 4 weekly recovery points (policy design).

## Scope and safety
This lab uses synthetic test data only. It must not back up, modify, or delete existing M04–M08 or M10 resources. No AWS or production resources will be created or changed. Recovery tests must use an isolated destination.

## Validation criteria
- Encrypted backup archive can be created.
- SHA-256 integrity verification succeeds.
- Recovery completes into an isolated directory.
- Restored files match the original test data.
- Evidence and limitations are documented.

## Implemented lab results
- Created an encrypted GPG AES-256 archive of three synthetic files.
- Verified the encrypted archive SHA-256 checksum successfully.
- Restored the archive into an isolated recovery directory.
- Compared restored data against the original using `diff -r`; all three files matched.
- Restricted encrypted backup and checksum file permissions to owner read/write.
- Recovery evidence: `validation/recovery-validation.json`.
- Recovery procedure: `recovery/recovery-runbook.md`.

## Known limitations
- Backup is stored locally in WSL; no off-site or immutable copy exists.
- RPO and RTO are documented targets and were not measured.
- Automated scheduling and retention rotation were not implemented.
- Host or storage loss resilience was not tested.
