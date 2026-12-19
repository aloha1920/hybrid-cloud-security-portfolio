# M01 — Terraform & Infrastructure as Code

**Status:** Practical implementation completed; local validation passed.  
**Repository:** [terraform-first-project](https://github.com/aloha1920/terraform-first-project)

## Project summary

Implemented a Terraform configuration using the HashiCorp Local Provider to manage two local files. Refactored the resource definitions into a reusable child module and documented local state management, backup, recovery, and verification.

## Architecture and implementation

- Root Terraform configuration calls the reusable module in `modules/local-files/`.
- The child module separates resource definitions, input variables, and outputs.
- Terraform `moved` blocks preserve the existing resource addresses during migration into the module.
- The root configuration retains the local-file data source and outputs.
- The project uses Terraform's default local backend.
- `docs/backend-state-management.md` documents state handling, backup procedures, recovery, integrity checks, and limitations.
- `.gitignore` excludes Terraform state, variable files, plans, and generated local files.
- GitHub Actions workflow validates Terraform formatting, initialization, configuration, planning, and Bash syntax. It uses read-only repository permissions, concurrency control, and a job timeout. It does not apply infrastructure changes.

## Validation evidence

| Check | Result |
|---|---|
| `git diff --check` | PASS |
| `terraform fmt -check -recursive` | PASS |
| `terraform validate` | PASS |
| `terraform plan -input=false -no-color` | PASS — No changes |
| `bash -n check_environment.sh` | PASS |
| State migration | PASS — 0 added, 0 changed, 0 destroyed |
| State backup SHA-256 integrity check | PASS |
| Isolated state readability / resource-address verification | PASS |

The managed local files were verified as:
- `hello-devops.txt` — `Hello aloha-devops-lab!`
- `environment.txt` — `Environment: development`

## Security and operational considerations

- No cloud resources were provisioned.
- No Terraform apply or destroy was part of the final audit.
- State backup verification covered checksum integrity and state readability/resource addresses in an isolated test directory; it was not a full infrastructure restore test.
- The CI workflow configuration is documented, but its latest GitHub Actions execution has not yet been independently verified in this portfolio update.

## Key outcomes

Demonstrated Terraform module composition, state migration using `moved` blocks, local state backup and verification, documentation, and CI validation hardening.

## Evidence source

Implementation and command results were verified in the `terraform-first-project` workspace during the M01 final audit on 19 December 2026.
