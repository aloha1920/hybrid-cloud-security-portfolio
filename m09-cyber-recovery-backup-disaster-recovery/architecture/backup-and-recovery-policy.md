# M09 Backup and Recovery Policy

## Purpose
Define a controlled backup and recovery approach for the M09 local security lab.

## Data scope
Only synthetic files created under the M09 test-data directory are in scope. Existing project modules, Kubernetes resources, Docker containers, and cloud resources are excluded.

## Recovery objectives
- Recovery Point Objective (RPO): 24 hours. This is the maximum target data-loss window for the lab scenario.
- Recovery Time Objective (RTO): 4 hours. This is the target time to restore the lab dataset.

These are illustrative lab objectives, not production service commitments.

## Backup controls
- Encrypt backup archives using authenticated encryption where supported by the selected tool.
- Restrict access to backup files and encryption secrets.
- Keep checksum evidence separate from the backup archive.
- Verify integrity before recovery.
- Never store encryption passwords or keys in Git.

## Retention design
- Daily recovery points: 7.
- Weekly recovery points: 4.
- Retention is a policy target; automated rotation is not assumed until implemented and tested.

## Recovery procedure
1. Verify the backup checksum.
2. Decrypt the archive using the authorized secret.
3. Restore into a new isolated directory.
4. Compare restored files with the source dataset.
5. Record recovery duration and validation results.

## Limitations
The local lab does not provide immutable off-site storage, cloud-region redundancy, enterprise key management, automated backup scheduling, or production disaster-recovery orchestration. A successful local restore does not prove resilience against loss of the host or storage device.
