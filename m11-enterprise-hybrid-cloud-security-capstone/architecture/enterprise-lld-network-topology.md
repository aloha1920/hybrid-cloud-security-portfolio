# M11 Enterprise Hybrid Cloud & Security Capstone
# Low-Level Design (LLD)

## 1. Purpose

This document translates the approved high-level architecture into a proposed
network, infrastructure, and security design. All network ranges and flows
are illustrative until validated against existing M01/M02 configurations.

## 2. Proposed Network Addressing

| Environment | Network | Proposed CIDR | Purpose |
|---|---|---|---|
| On-premises simulation | Enterprise services | 10.10.10.0/24 | User-facing and business services |
| On-premises simulation | Management | 10.10.20.0/24 | Restricted administration |
| On-premises simulation | Kubernetes workloads | 10.10.30.0/24 | Workload-facing network segment |
| On-premises simulation | Observability | 10.10.40.0/24 | Metrics, dashboards, and logs |
| On-premises simulation | IoT/OT simulation | 10.10.50.0/24 | MQTT and connected-device lab |
| Hybrid transit | VPN transit | 10.10.254.0/30 | Proposed routed tunnel transit |
| Cloud design | Public subnet A | 10.20.10.0/24 | Controlled public entry points |
| Cloud design | Private application subnet A | 10.20.20.0/24 | Private application workloads |
| Cloud design | Private management subnet A | 10.20.30.0/24 | Restricted management services |
| Cloud design | Private data subnet A | 10.20.40.0/24 | Data services without direct public exposure |

**Addressing constraints:**
- These are proposed ranges, not confirmed deployed networks.
- Validate all ranges for overlap with M02, Docker, Minikube, and host networks.
- Kubernetes Pod and Service CIDRs must be checked separately.
- Do not apply these ranges to an existing network without approval.

## 3. Logical Network Topology

```mermaid
flowchart TB
    USERS[Enterprise Users]
    ADMIN[Privileged Administrators]
    subgraph LOCAL[Local / On-Premises Simulation]
        USERNET[Enterprise Services]
        MGMT[Management Zone]
        KUBE[Kubernetes Workload Zone]
        OBS[Observability Zone]
        IOT[IoT / MQTT Zone]
        SOC[SOC / SIEM]
        BACKUP[Recovery Environment]
    end
    subgraph BOUNDARY[Hybrid Security Boundary]
        FW1[On-Prem Firewall]
        VPN[VPN Gateway Design]
        FW2[Cloud Security Controls]
    end
    subgraph AWS[Cloud Network - Design Only]
        PUB[Public Subnet]
        APP[Private Application Subnet]
        DATA[Private Data Subnet]
        IAM[Cloud IAM]
    end
    USERS --> USERNET
    ADMIN --> MGMT
    USERNET --> FW1
    MGMT --> FW1
    KUBE --> OBS
    OBS --> SOC
    IOT --> SOC
    KUBE --> BACKUP
    FW1 --> VPN
    VPN --> FW2
    FW2 --> PUB
    PUB --> APP
    APP --> DATA
    IAM --> APP
```

## 4. Routing Design

| Source | Destination | Route / boundary | Policy |
|---|---|---|---|
| Enterprise services | Approved application endpoints | Internal routing | Allow documented services only |
| Management zone | Infrastructure management | Management firewall policy | Restricted administrators only |
| Kubernetes workloads | Observability | Internal service routing | Required telemetry only |
| IoT simulation | MQTT broker | IoT-to-service boundary | MQTT access only |
| Observability | SOC/SIEM | Approved log forwarding | Authenticated and restricted |
| Local environment | Cloud private networks | Proposed VPN transit | Explicit route allowlist |
| Public subnet | Private application subnet | Cloud internal routing | Required application ports only |
| Private application subnet | Private data subnet | Cloud internal routing | Database/service-specific access only |
| Internet | Private data subnet | No direct route | Deny |

## 5. Proposed Communication Matrix

| Source | Destination | Protocol / port | Purpose | Security policy |
|---|---|---|---|---|
| User clients | Approved web application | HTTPS / TCP 443 | Application access | TLS required |
| Administrators | Management endpoints | SSH / TCP 22 or HTTPS / TCP 443 | Administration | Restricted source and identity |
| IoT clients | MQTT broker | MQTT TLS / TCP 8883 | Device messaging | TLS and authentication recommended |
| Kubernetes targets | Prometheus | HTTP / TCP 9090 | Metrics scraping | Restricted monitoring access |
| Administrators | Grafana | HTTPS / TCP 443 via approved ingress | Dashboards | Authenticated access |
| Log agents | Loki | TCP 3100 or secured gateway | Log ingestion | Restrict and authenticate |
| Workloads | DNS resolver | UDP/TCP 53 | Name resolution | Approved resolver only |
| Cloud application | Cloud data service | Service-specific | Application data | Private access and least privilege |

Ports in this table are design references, not evidence of deployed listeners.
Actual service endpoints and ports must be confirmed during implementation.

## 6. Security Boundary Controls
Local infrastructure
- Restrict host administration to authorized accounts.
- Keep Docker management interfaces inaccessible to untrusted networks.
- Separate management and workload access.
- Apply host firewall and container hardening.
Kubernetes
- Use namespace isolation and RBAC.
- Apply Pod Security Standards.
- Enforce NetworkPolicies only where supported by the installed CNI.
- Restrict ServiceAccount permissions and secret access.
- Scan images before release.
Hybrid connectivity
- Use a site-to-site VPN design with authenticated peers.
- Restrict routes to approved enterprise and cloud CIDRs.
- Deny unnecessary inbound and lateral traffic.
- Monitor tunnel health and configuration changes.
Cloud
- Use private subnets for application and data services.
- Restrict public ingress to explicitly approved endpoints.
- Apply security groups and network ACLs as separate controls.
- Use IAM roles and least-privilege policies.
- Keep data services off direct public exposure.
IoT / OT
- Isolate connected-device networks from enterprise user networks.
- Permit only approved MQTT broker communication.
- Use unique device identities and topic-level ACLs.
- Prefer TLS-protected MQTT communication.
- Do not route lab traffic to production OT equipment.
## 7. Service Placement

| Service | Proposed location | Exposure |
|---|---|---|
| Application workloads | Kubernetes workload zone | Approved application entry point |
| Prometheus | Observability zone | Internal monitoring access |
| Grafana | Observability zone | Authenticated administrator/user access |
| Loki | Observability zone | Restricted log ingestion and query |
| SOC/SIEM tooling | Security operations zone | Restricted analyst access |
| MQTT broker | IoT lab zone | Approved device clients only |
| Backup repository | Recovery environment | Restricted backup and restore access |
| Cloud application services | Private cloud subnet | Through approved private routes |

## 8. Implementation Dependencies
1. Compare proposed CIDRs with M02 Terraform variables and outputs.
2. Identify actual Docker and Minikube network ranges.
3. Confirm the active Kubernetes CNI and NetworkPolicy support.
4. Confirm existing observability service endpoints without changing them.
5. Validate the intended cloud route design using Terraform plan only.
6. Obtain explicit approval before creating or modifying cloud resources.
## 9. LLD Status and Limitations
- Status: PROPOSED DESIGN.
- No network configuration has been applied.
- No VPN tunnel has been created.
- No cloud resources have been deployed.
- Proposed ports and CIDRs require implementation-time validation.
- This design does not claim production readiness.

## Network Address Plan Reference

See the portfolio-wide [Network Address Plan](../../docs/network-plan.md)
for the consolidated comparison of M02 and M11 proposed CIDR ranges,
recorded network inventory, validation gaps and change-control status.

The plan remains a draft and does not authorize infrastructure changes.
