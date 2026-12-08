# HTTP Connectivity Test Report

## Application
Kubernetes Platform Security & Resource Governance

## Environment
- Cluster: netpol-lab
- Context: kind-netpol-lab
- CNI: Calico v3.33.1
- Kubernetes: v1.36.1

## Source
- Namespace: netpol-client
- Pod: client
- Pod IP: 192.168.244.13

## Destination
- Namespace: netpol-test
- Pod: web
- Pod IP: 192.168.244.15
- Service: web
- ClusterIP: 10.96.122.93
- Port: TCP/80

## Initial Problem
HTTP requests from the client timed out before remediation.

The web server returned HTTP 200 when tested locally.
The client namespace had DNS and HTTPS egress allow policies,
but no HTTP egress allow policy.

## Remediation
Created and applied:

- NetworkPolicy: allow-web-http-egress
- Namespace: netpol-client
- Destination namespace: netpol-test
- Destination Pod selector: app=web
- Protocol: TCP
- Port: 80

## Post-remediation Results

| Test | Expected Result | Observed Result |
|---|---|---|
| Client to Web Pod IP | HTTP 200 | HTTP 200 |
| Client to Web Service ClusterIP | HTTP 200 | HTTP 200 |
| Client to Web Service DNS name | HTTP 200 | HTTP 200 |

## Conclusion
All three HTTP connectivity tests succeeded after applying
the targeted egress NetworkPolicy.

The results confirm that the missing TCP/80 egress permission
was the cause of the observed connectivity failure.

## Security Outcome
- Default-deny egress retained.
- Existing DNS and HTTPS policies retained.
- HTTP egress restricted to the web Pod in netpol-test.
- No unrestricted egress rule introduced.
