# M09 Recovery Runbook

## Purpose
Restore the encrypted synthetic lab backup into an isolated recovery directory.

## Preconditions
- Authorized access to the encrypted backup.
- The GPG passphrase is available through a secure channel.
- Sufficient free disk space exists.
- The recovery destination is new and isolated.

## Recovery procedure
1. Verify the encrypted archive checksum from the repository root:
   `sha256sum -c m09-cyber-recovery-backup-disaster-recovery/backup/m09-synthetic-backup.tar.gz.gpg.sha256`
2. Create an isolated destination:
   `mkdir -p m09-cyber-recovery-backup-disaster-recovery/recovery/restored-data`
3. Decrypt and extract the archive into that destination:
   `gpg --decrypt m09-cyber-recovery-backup-disaster-recovery/backup/m09-synthetic-backup.tar.gz.gpg | tar -xzf - -C m09-cyber-recovery-backup-disaster-recovery/recovery/restored-data`
4. Compare the restored dataset:
   `diff -r m09-cyber-recovery-backup-disaster-recovery/test-data m09-cyber-recovery-backup-disaster-recovery/recovery/restored-data/test-data`
5. Record the outcome and investigate any mismatch before declaring recovery successful.

## Security requirements
- Never place the GPG passphrase or encryption key in source control.
- Keep encrypted backup and checksum files owner-readable only.
- Do not restore over production or existing module data.
- Preserve the original backup until recovery validation is complete.

## Lab limitations
This runbook was tested with synthetic data in local WSL only. Off-site recovery, immutable storage, automated scheduling, retention rotation, host-loss recovery, and measured RPO/RTO remain out of scope.
