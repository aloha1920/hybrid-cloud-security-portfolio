# M11 Enterprise Hybrid Cloud & Security Capstone
# High-Level Design (HLD)

## 1. Executive Summary

This capstone integrates the capabilities demonstrated in M01 through M10 into an enterprise hybrid cloud security architecture. Local simulation is the primary implementation environment. Cloud resources remain design-only unless deployment is explicitly authorized.

## 2. Business Requirements

| ID | Requirement | Expected outcome |
|---|---|---|
| BR-01 | Secure enterprise connectivity | Controlled communication between environments |
| BR-02 | Service availability | Health monitoring and recovery procedures |
| BR-03 | Controlled access | Least privilege and identity controls |
| BR-04 | Secure application delivery | Automated security checks in CI/CD |
| BR-05 | Security visibility | Centralized logs, metrics, and alerting |
| BR-06 | Incident readiness | Detection, investigation, and response |
| BR-07 | Recoverability | Verified backup and recovery process |
| BR-08 | Connected-device security | OT/ICS and IoT security controls |

## 3. Security Requirements

- Apply least privilege to users, workloads, and service identities.
- Segment networks and restrict inter-zone communication.
- Encrypt sensitive communications where supported.
- Protect credentials; never commit secrets to source control.
- Scan application dependencies and container images.
- Monitor infrastructure, workloads, and security events.
- Maintain auditable incident and recovery evidence.
- Apply security changes through documented processes.

## 4. High-Level Architecture

```mermaid
flowchart TB
    U[Enterprise Users and Administrators]
    subgraph ONPREM[On-Premises / Local Lab]
        WSL[Linux WSL Environment]
        K8S[Minikube Kubernetes]
        APP[Containerized Application]
        MON[Prometheus Grafana Loki]
        SOC[SOC / SIEM Lab]
        MQTT[IoT MQTT Lab]
        BACKUP[Backup and Recovery Lab]
    end
    subgraph DMZ[Hybrid Connectivity Boundary]
        FW[Firewall and Access Controls]
        VPN[VPN Design / Secure Gateway]
    end
    subgraph CLOUD[Cloud - Design and Terraform Validation]
        VPC[Cloud VPC]
        SUB[Private and Public Subnets]
        IAM[Cloud IAM]
        LOG[Cloud Logging and Monitoring Design]
    end
    U --> WSL
    WSL --> K8S
    K8S --> APP
    K8S --> MON
    APP --> MON
    MON --> SOC
    MQTT --> SOC
    BACKUP --> WSL
    WSL --> FW
    FW --> VPN
    VPN --> VPC
    VPC --> SUB
    IAM --> VPC
    SUB --> LOG
```

## 5. Trust Zones

| Zone | Components | Trust level | Main controls |
|---|---|---|---|
| User access | Enterprise users and administrators | Untrusted until authenticated | Identity verification and MFA design |
| Local infrastructure | WSL and Docker host | Restricted | Host hardening and access control |
| Container workloads | Docker and Kubernetes workloads | Isolated | RBAC, PSS, image scanning |
| Management | Administrative interfaces | Privileged | Least privilege and controlled access |
| Observability | Metrics, logs, dashboards | Restricted | Authentication and access control |
| Security operations | SOC/SIEM lab | Restricted | Detection and evidence integrity |
| IoT | MQTT-connected devices | Untrusted device zone | Authentication, ACL design, segmentation |
| Cloud | VPC and cloud services | Separate security boundary | IAM, routing, security groups, network ACLs |

## 6. High-Level Network Flow

1. Users access services through approved entry points.
2. Administrative access is separated from application traffic.
3. Kubernetes workloads communicate through approved services and policies.
4. Metrics and logs are forwarded to observability services.
5. Security events are available for SOC investigation.
6. IoT devices communicate through controlled MQTT interfaces.
7. Hybrid connectivity is represented by a secure gateway/VPN design.
8. Cloud subnets use explicit routing and access restrictions.

## 7. Availability and Recovery

- Monitor service health and infrastructure metrics.
- Define SLI and SLO targets in the SRE workstream.
- Maintain backup integrity evidence.
- Document recovery dependencies and procedures.
- Distinguish measured recovery results from proposed RTO/RPO targets.

## 8. Existing Project Reuse

| Module | Capstone contribution |
|---|---|
| M01 | Terraform and infrastructure-as-code foundation |
| M02 | AWS hybrid network architecture and Terraform plan |
| M03 | Kubernetes security and container scanning |
| M04 | Prometheus, Grafana, Alertmanager, Loki, Alloy |
| M05 | Linux and Docker hardening |
| M06 | GitHub Actions DevSecOps pipeline and SBOM |
| M07 | SOC/SIEM investigation and evidence |
| M08 | RBAC and Zero Trust validation |
| M09 | Backup, checksum, and recovery validation |
| M10 | OT/ICS, MQTT, and mobile security design |

## 9. Scope and Assumptions

- The local lab is the primary implementation environment.
- Cloud architecture is designed and validated without deploying AWS resources.
- Existing M04, M07, M09, and M10 resources must remain undisturbed.
- Any new infrastructure deployment requires explicit authorization.
- Production readiness and regulatory compliance are not claimed by this HLD.

## 10. HLD Status

- Status: INITIAL DESIGN
- Implementation status: NOT YET VALIDATED
- Cloud deployment: NOT AUTHORIZED
