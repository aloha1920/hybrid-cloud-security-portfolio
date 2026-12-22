# M05 — Linux & Docker Security

## Objective

Demonstrate Linux security auditing, Docker image vulnerability
assessment, and container hardening using a local Docker environment.

## Environment

- OS: Ubuntu 26.04.1 LTS on WSL2
- Docker Engine: 29.1.3
- Trivy: 0.77.0
- Application: Python 3.13 HTTP server
- Base image: python:3.13-alpine

## Linux security audit

The lab reviewed:
- Docker daemon and socket permissions
- Docker group membership
- Container privilege and runtime configuration
- Linux kernel security parameters
- Sensitive system file permissions
- SSH server availability
- Firewall tooling availability

Temporary kernel hardening was tested:
- kernel.kptr_restrict=2
- kernel.dmesg_restrict=1

These sysctl changes were not persisted because the environment
runs under WSL2.

## Docker image security assessment

Initial image: m05-secure-app:1.0

The initial OS scan identified:
- 4 HIGH
- 6 MEDIUM
- 3 LOW
- 0 CRITICAL

The findings affected Alpine BusyBox-related packages and sqlite-libs.

The Python package findings from the broader Trivy scan were
investigated separately. The image's Python package metadata
showed pip 26.2.2 only. Therefore those Python findings were not
treated as confirmed installed-package findings.

## Remediation

The Dockerfile was updated to run:

    RUN apk update && apk upgrade --no-cache

A new image was built:

    m05-secure-app:1.1

The updated OS vulnerability scan reported zero vulnerabilities.

This result applies to the OS package scan only. It does not
establish that the complete image is free of all vulnerabilities.

## Container hardening

The image 1.1 test container was configured with:

- Non-root user: 1000:1000
- Read-only root filesystem
- All Linux capabilities dropped
- no-new-privileges enabled
- Privileged mode disabled
- PID limit: 100
- Memory limit: 128 MiB
- CPU limit: 0.5
- Port bound to 127.0.0.1:18081

## Functional verification

- GET / returned HTTP 200
- GET /health returned HTTP 200
- GET /not-found returned HTTP 404
- Container health status: healthy

## Evidence

- evidence/hello-world-scan.json
- evidence/mosquitto-scan.json
- evidence/m05-secure-app-scan.json
- evidence/m05-secure-app-os-scan.json
- evidence/m05-secure-app-1.1-os-scan.json

The Mosquitto scan is an audit artifact only. The M10 Mosquitto
container and image were not modified.

## Limitations

- This is a local WSL2 lab, not a production Linux host.
- Docker group membership grants powerful Docker daemon access.
- WSL2 firewall and kernel behavior may differ from a native server.
- The OS scan result does not replace a complete application,
  dependency, configuration, or runtime security assessment.
- The legacy Docker builder warning remains; Buildx was unavailable
  in this environment at the time of the lab.
- No production deployment was performed.

## Conclusion

M05 demonstrates Linux security inspection, vulnerability-driven
image remediation, hardened Docker runtime configuration, and
functional verification with documented limitations.

## GitHub Publication Evidence

The M05 lab was committed and pushed successfully to the main branch.

![M05 GitHub publication evidence](evidence/screenshots/github-m05-commit.webp)
