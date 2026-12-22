# M11.06 Observability and SRE Integration Design

## 1. Objective

Integrate the existing M04 local observability implementation into the enterprise hybrid cloud capstone. Reuse the deployed monitoring and logging stack without modifying existing M04 resources.

## 2. Observability Architecture

The local lab architecture consists of:
- Prometheus for metrics collection and querying.
- Grafana for metrics and log visualization.
- Alertmanager for alert management.
- Grafana Loki for log storage and querying.
- Grafana Alloy for Kubernetes Pod log discovery and forwarding.

Primary data flows:
- Kubernetes targets -> Prometheus -> Grafana.
- Prometheus alerts -> Alertmanager.
- Kubernetes Pod logs -> Alloy -> Loki -> Grafana.

This is a local Minikube implementation, not a production deployment.

## 3. Environment and Deployment

- Platform: Ubuntu on Windows WSL.
- Kubernetes: Minikube using Docker driver.
- Kubernetes version: v1.37.0.
- Namespace: observability.
- Deployment method: Helm.
- kube-prometheus-stack chart: 96.9.1.
- Loki chart: 22.6.0.
- Alloy chart: 1.17.0.
- Loki: single-binary mode with local filesystem storage and 5Gi persistent volume.
- Alloy: DaemonSet.

## 4. Existing Validation Evidence

### Prometheus
- Readiness endpoint: PASS.
- Active scrape targets: 17.
- UP targets: 14.
- DOWN targets: 3.
- The three unreachable targets are kube-controller-manager, kube-etcd, and kube-scheduler.
- The control-plane processes listen on loopback inside the Minikube container; scraping the Minikube node IP returns connection refused.
- The limitation was documented rather than bypassed by exposing additional control-plane endpoints.

### Grafana
- Grafana API authentication: PASS.
- Kubernetes Cluster dashboard API: PASS.
- Dashboard panels: 22.
- Loki datasource health: OK.

### Loki and Alloy
- Loki ingestion test: PASS.
- Loki query through Grafana: PASS.
- Retrieved test log: M04 Loki ingestion test successful.
- Kubernetes Pod log collection through Alloy: validated.

### Alertmanager
- Alertmanager is installed.
- Grafana datasource is present.
- Custom alert-rule firing and notification delivery have not been validated.

## 5. SLI and SLO Design

The following are proposed service indicators and objectives for future validation. They are not measured production SLO results.

| Service indicator | Proposed objective | Measurement status |
|---|---|---|
| Application availability | 99.5% monthly | Not measured |
| HTTP request success rate | 99% successful requests | Not measured |
| Application latency | 95% of requests under 500 ms | Not measured |
| Monitoring target health | At least 95% of expected targets UP | Current observed result: 14/17 |
| Log ingestion | Test log searchable within 2 minutes | Basic ingestion/query PASS; latency not measured |
| Alert delivery | Test notification delivered within 5 minutes | Not tested |

The objectives require application traffic, defined measurement windows, and alert delivery testing before they can be reported as achieved.

## 6. Operational Monitoring and Alerting

Recommended operational signals:
- Kubernetes node and Pod health.
- Container restarts and resource saturation.
- Application availability and request latency.
- Prometheus target health.
- Log ingestion and query availability.
- Persistent volume capacity and storage health.
- Alertmanager queue and notification delivery.

Recommended alert scenarios:
- Application availability below objective.
- Elevated HTTP error rate or latency.
- Repeated container restarts.
- Critical monitoring target unavailable.
- Persistent volume nearing capacity.
- Log ingestion failure.
- Alert notification delivery failure.

These are recommended alert scenarios; custom rule firing and notification delivery remain unverified.

## 7. Security and Resilience Limitations

- Minikube is a single-node cluster.
- Loki authentication is disabled.
- Production TLS and external identity integration are not configured.
- No high-availability architecture is configured.
- Loki uses local filesystem storage.
- Local PVC data may be lost if associated storage is deleted.
- Three control-plane scrape targets are DOWN.
- Alert notification delivery has not been validated.

The existing configuration must not be treated as production-ready.

## 8. Evidence References

Existing M04 evidence:
- `m04-observability/evidence/prometheus-readiness.txt`
- `m04-observability/evidence/prometheus-targets-summary.txt`
- `m04-observability/evidence/prometheus-targets.json.gz`
- `m04-observability/evidence/grafana-dashboard-validation.txt`
- `m04-observability/evidence/grafana-loki-datasource.json`
- `m04-observability/evidence/grafana-loki-health.json`
- `m04-observability/evidence/grafana-loki-query.json`
- `m04-observability/runbooks/observability-operations.md`

## 9. Acceptance Criteria

- Existing monitoring and logging architecture is documented.
- Prometheus, Grafana, Loki, Alloy, and Alertmanager roles are identified.
- Existing validation results and the three DOWN targets are recorded.
- SLI/SLO objectives are clearly distinguished from measured results.
- Alert delivery testing gaps are explicit.
- Security, availability, and storage limitations are documented.
- No existing M04 services or resources are modified.
