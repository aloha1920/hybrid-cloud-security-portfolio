# M11.04 DevSecOps and CI/CD Security Design

## 1. Objective

Integrate the existing M06 DevSecOps pipeline into the enterprise hybrid cloud capstone. The existing workflow is reused as the baseline security pipeline. This document does not trigger a deployment or modify the existing workflow.

## 2. Existing CI/CD Pipeline

Workflow:
`.github/workflows/m06-devsecops.yml`

Pipeline jobs and controls:
1. Checkout source using actions/checkout.
2. Set up Python 3.13.
3. Run Python unittest discovery.
4. Run Bandit static application security testing.
5. Audit Python dependencies with pip-audit when dependencies are present.
6. Build the Docker application image.
7. Generate a CycloneDX SBOM using Trivy.
8. Scan the Docker image for HIGH and CRITICAL vulnerabilities.
9. Upload the SBOM as a GitHub Actions artifact.

The workflow uses GitHub-hosted Ubuntu runners and declares `contents: read` permissions.

## 3. Existing Execution Evidence

The GitHub Actions run list showed:
- Run `50994285741`: successful.
- Run `50993895891`: failed.
- Run `50993799849`: failed.

The latest listed successful run is evidence that the M06 pipeline completed successfully for that run. Historical failures remain part of the execution history and are not concealed.

## 4. Enterprise Pipeline Integration

The capstone reuses the M06 security pipeline as the application build and validation baseline.

Proposed enterprise release flow:
1. Developer submits a change through version control.
2. CI executes unit tests and source security checks.
3. Dependency vulnerabilities are audited.
4. Container image is built.
5. SBOM is generated and retained.
6. Container image vulnerability scan is performed.
7. Release review and approval are required before any production deployment.
8. Deployment is performed only through an explicitly authorized environment and controlled release process.

Steps 7 and 8 are proposed enterprise controls, not existing M06 workflow functionality.

## 5. Existing Security Controls

- Source-code SAST using Bandit.
- Dependency auditing using pip-audit.
- Container image vulnerability scanning using Trivy.
- CycloneDX SBOM generation.
- GitHub Actions artifact upload.
- Read-only repository contents permission.

## 6. Gaps and Recommended Controls

The current M06 workflow does not demonstrate:
- Dedicated secret scanning.
- Terraform/IaC security scanning.
- Explicit protected-environment deployment approval.
- Image signing or signature verification.
- SBOM signing or provenance attestation.
- Production deployment controls.
- A documented vulnerability exception and risk-acceptance process.

These are identified as enterprise integration gaps, not claims that the existing pipeline is insecure in every respect.

## 7. Security Considerations

- Keep workflow permissions at the minimum required level.
- Avoid placing credentials in source code or build logs.
- Use protected GitHub environments and approval gates before authorized production deployment.
- Store deployment credentials in an approved secrets-management mechanism.
- Review third-party GitHub Actions versions and pin actions to verified immutable references where appropriate.
- Review Docker socket access in CI runners because it grants substantial host-level control to the process using it.
- Retain SBOM and scan evidence for release traceability.

## 8. Current Status and Limitations

- Status: INTEGRATED DESIGN USING EXISTING M06 PIPELINE.
- Latest listed M06 workflow run: successful.
- Two earlier listed runs: failed.
- No production deployment was performed by this capstone step.
- No new CI workflow was created or triggered.
- Additional IaC, secret-scanning, signing, and approval controls remain proposed improvements.

## 9. Acceptance Criteria

- Existing M06 workflow is documented and referenced.
- SAST, dependency audit, image scanning, and SBOM controls are mapped.
- Existing run results are recorded accurately.
- Pipeline gaps are identified.
- Production deployment remains subject to explicit authorization.
