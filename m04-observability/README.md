# M04 — Observability and SRE Lab

## 1. Objective

Deploy and validate a local Kubernetes observability stack using Prometheus, Grafana, Alertmanager, Loki and Grafana Alloy.

This is a local Minikube laboratory implementation, not a production deployment.

## 2. Architecture

Kubernetes Cluster
- Prometheus -> Grafana
- Prometheus -> Alertmanager
- Kubernetes Pod Logs -> Alloy -> Loki -> Grafana

## 3. Components

| Component | Purpose |
|---|---|
| Prometheus | Metrics collection and querying |
| Grafana | Metrics and log visualization |
| Alertmanager | Alert management |
| Loki | Log storage and querying |
| Alloy | Kubernetes Pod log collection and forwarding |

## 4. Deployment Environment

- Platform: Ubuntu on Windows WSL
- Kubernetes: Minikube
- Driver: Docker
- Kubernetes version: v1.37.0
- Namespace: observability
- Installation: Helm

### Helm chart versions

| Chart | Version |
|---|---:|
| kube-prometheus-stack | 96.9.1 |
| Loki | 22.6.0 |
| Alloy | 1.17.0 |

Application versions:
- Prometheus Operator stack: v0.96.0
- Loki: v3.7.11
- Alloy: v1.23.0

## 5. Configuration

Helm configuration files:
- helm/monitoring-values.yaml
- helm/loki-values.yaml
- helm/alloy-values.yaml

Loki uses single-binary deployment and local filesystem storage with a 5Gi persistent volume.

Alloy runs as a DaemonSet and discovers Kubernetes Pod logs.

Grafana has Prometheus, Alertmanager and Loki data sources.

## 6. Validation Results

### Prometheus

- Readiness endpoint: PASS
- Active scrape targets: 17
- UP targets: 14
- DOWN targets: 3

Unreachable Minikube control-plane targets:
- kube-controller-manager: 192.168.49.2:10257
- kube-etcd: 192.168.49.2:2381
- kube-scheduler: 192.168.49.2:10259

The control-plane processes listen on 127.0.0.1 inside the Minikube container. Prometheus scrapes the Minikube node IP and receives connection refused.

This limitation was documented rather than bypassed by exposing additional control-plane endpoints.

### Grafana

- Grafana API authentication: PASS
- Kubernetes Cluster dashboard API: PASS
- Dashboard panels: 22
- Loki datasource health: OK

### Loki and Alloy

- Loki ingestion test: PASS
- Loki query through Grafana: PASS
- Retrieved test log: M04 Loki ingestion test successful
- Kubernetes Pod log collection through Alloy: validated.

### Alertmanager

Alertmanager is installed and its Grafana datasource is present.

Custom alert-rule firing and notification delivery have not yet been validated.

## 7. Evidence

Evidence files are stored in evidence/:
- Grafana Loki datasource configuration
- Grafana Loki datasource health response
- Loki query response through Grafana
- Kubernetes dashboard validation
- Prometheus readiness response
- Prometheus target summary
- Compressed Prometheus target API response

## 8. Security and Operational Limitations

This implementation is for a local lab only.

- Minikube is a single-node cluster.
- Loki uses single-binary mode.
- Loki authentication is disabled (auth_enabled: false).
- Local filesystem storage is not a resilient distributed storage backend.
- No production TLS or external identity integration is configured.
- No high-availability architecture is configured.
- Three control-plane scrape targets are DOWN.
- Alert notification delivery has not been validated.
- Local PVC data may be lost if the associated storage is deleted.

Do not use this configuration as-is for production workloads.

## 9. Operational Guidance

See runbooks/observability-operations.md.

Check Kubernetes Pod health, Prometheus targets, Grafana datasource health and Loki ingestion when troubleshooting.

## 10. GitHub Publication Evidence

The screenshot below confirms that the M04 observability project was committed and pushed to the public GitHub repository.

![M04 GitHub commit evidence](evidence/screenshots/github-m04-commit.webp)
