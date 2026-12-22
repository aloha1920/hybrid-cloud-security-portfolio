# M06 - DevSecOps and Software Supply Chain Security

## Objective

Build and validate a secure application delivery pipeline using automated testing, static application security testing, container vulnerability scanning, and software bill of materials generation.

## Project Structure

- `app/`: Application source code and Dockerfile.
- `tests/`: Automated application tests.
- `evidence/`: Security scan reports and SBOM artifacts.
- `requirements.txt`: Python dependency declaration.

## Local Validation

Run from the `m06-devsecops-supply-chain` directory:

- `python3 -m unittest discover -s tests -v`
- `python3 -m py_compile app/app.py tests/test_app.py`

## Container Build

- `docker build -t m06-secure-app:local app/`

## Security Controls

- Automated unit tests.
- Bandit static application security testing in CI.
- Python dependency audit when third-party dependencies are declared.
- Trivy container vulnerability scanning.
- CycloneDX SBOM generation.
- Non-root application user.
- Hardened runtime validation with read-only filesystem and dropped Linux capabilities.

## CI/CD

The GitHub Actions workflow is located at `.github/workflows/m06-devsecops.yml`.

It runs application tests, security checks, builds the container image, generates a CycloneDX SBOM, scans the image, and uploads the SBOM as an artifact.

## Limitations

Local validation does not prove that the remote GitHub Actions workflow has passed. Remote workflow execution and artifact upload must be verified separately.
