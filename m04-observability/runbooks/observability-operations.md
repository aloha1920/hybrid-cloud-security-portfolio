# M04 Observability Operations Runbook

## 1. Scope

This runbook covers the local Minikube observability stack in the observability namespace. It does not cover AWS or production systems.

## 2. Check component health

Run in Ubuntu WSL:
- kubectl get pods -n observability
- kubectl get services -n observability
- kubectl get pvc -n observability
- helm list -n observability

Confirm Prometheus, Grafana, Alertmanager, Loki and Alloy are healthy.

## 3. Check Prometheus

Start a port-forward:
kubectl port-forward -n observability svc/monitoring-kube-prometheus-prometheus 9090:9090

In another terminal:
- curl -sS http://127.0.0.1:9090/-/ready
- curl -sSG http://127.0.0.1:9090/api/v1/query --data-urlencode query=up
- curl -sS http://127.0.0.1:9090/api/v1/targets

Investigate targets reporting DOWN and inspect their lastError.

## 4. Check Grafana

Start a port-forward:
kubectl port-forward -n observability svc/monitoring-grafana 3000:80

In another terminal, check authentication:
curl -sS -u admin:$(cat ~/.grafana-admin-password) http://127.0.0.1:3000/api/user

Check Loki datasource health:
curl -sS -u admin:$(cat ~/.grafana-admin-password) http://127.0.0.1:3000/api/datasources/uid/ag80dygsrv3swd/health

Keep the Grafana password outside Git.

## 5. Check Loki and Alloy

- kubectl get pods -n observability
- kubectl logs -n observability daemonset/alloy --tail=100
- kubectl get svc -n observability loki loki-gateway

A successful Loki ingestion request returns HTTP 204.
A successful Loki query returns JSON status success.

## 6. Known limitations

- Three Prometheus control-plane targets are DOWN.
- Minikube control-plane metrics listen on loopback inside the Minikube container.
- Loki authentication is disabled.
- Loki uses single-binary mode and local filesystem storage.
- This is a single-node local lab, not a production HA deployment.
- Alert notification delivery has not yet been validated.

## 7. Recovery precautions

- Do not delete PVCs without approval.
- Do not delete the observability namespace without approval.
- Do not change control-plane bind addresses casually.
- Do not stop or modify the separate M10 Mosquitto container.
- Preserve evidence before restarting or reinstalling components.
- Check Helm release status before attempting an upgrade.

## 8. Security

- Keep Grafana credentials outside Git.
- Do not expose monitoring endpoints publicly.
- Treat this stack as a lab environment, not production.
- Review TLS, authentication, access control, storage and HA before production use.
