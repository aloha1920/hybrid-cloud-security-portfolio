# M11 Capstone Requirements and Acceptance Criteria

## 1. Functional Requirements

| ID | Requirement | Acceptance evidence |
|---|---|---|
| FR-01 | Hybrid architecture is documented | HLD and LLD |
| FR-02 | Terraform infrastructure is validated | Terraform validation and plan |
| FR-03 | Kubernetes security is demonstrated | Manifests and test evidence |
| FR-04 | DevSecOps checks execute | CI workflow results |
| FR-05 | IAM and Zero Trust are documented and tested | Access matrix and RBAC evidence |
| FR-06 | Monitoring and logging are available | Dashboard and target evidence |
| FR-07 | Security incident handling is documented | Detection and investigation evidence |
| FR-08 | Recovery process is tested | Backup and restore evidence |
| FR-09 | OT/IoT/mobile risks are addressed | M10 integration evidence |
| FR-10 | Enterprise risks are assessed | Risk register and remediation plan |

## 2. Non-functional Requirements

- Security controls must follow least privilege.
- Evidence must be reproducible and traceable.
- Secrets must not be stored in Git.
- Existing completed module environments must not be disrupted.
- Cloud deployment must remain disabled unless separately authorized.
- Limitations and untested controls must be explicitly recorded.

## 3. Acceptance Approach

Each requirement is marked PASS only when supported by actual evidence. Design-only work is identified as DESIGN, and untested controls are identified as NOT TESTED. A Terraform plan is not proof of cloud deployment.
