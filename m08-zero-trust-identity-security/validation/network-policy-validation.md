# M08 Network Policy Validation Record

## Objective
Define a namespace-scoped Zero Trust network segmentation baseline.

## Environment
- Kubernetes distribution: Minikube
- Current CNI observed: kindnet
- Target namespace: `m08-zero-trust`
- Existing M04 and M07 workloads are outside the M08 namespace.

## Designed Controls
1. Default-deny ingress and egress for Pods in the M08 namespace.
2. Explicit DNS egress permission to CoreDNS on UDP/TCP port 53.
3. Explicit ingress permission to `m08-target` Pods from `m08-client` Pods on TCP port 8080.

## Validation Status
- Manifest authored and retained as design evidence.
- Manifest has NOT been applied to the cluster.
- NetworkPolicy enforcement has NOT been demonstrated.
- The observed `kindnet` CNI is not being treated as proof of NetworkPolicy enforcement.
- No network isolation or traffic-blocking test is claimed as successful.

## Safety and Scope
No CNI changes, cluster-wide modifications, workload changes, or NetworkPolicy applications were performed for this design record. M04, M07, and M10 were intentionally left untouched.

## Next Validation Requirement
Before implementation, use an isolated Kubernetes environment with a NetworkPolicy-capable CNI. Validate permitted and denied traffic, including DNS resolution, and retain command output as evidence.
