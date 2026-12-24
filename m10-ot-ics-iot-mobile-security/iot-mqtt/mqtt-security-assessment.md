# MQTT Security Assessment

## Assessment scope

This assessment distinguishes the pre-existing local MQTT broker from the
dedicated isolated test broker.

The pre-existing broker was not modified. Authentication, topic ACL, and
TLS behavior were tested against the isolated `m10-mqtt-isolated-test`
container using host-loopback ports 1884 and 8884.

## Observed controls

| Control | Observation | Assessment |
|---|---|---|
| Anonymous access | `allow_anonymous false`; anonymous connection returned CONNACK code 5 | Tested on isolated broker |
| Password authentication | Dedicated publisher, subscriber, and admin identities connected successfully | Tested on isolated broker |
| Password file permissions | `0640` observed | Restricted to owner/group |
| Topic authorization | ACL file configured with per-identity topic rules | Tested on isolated broker |
| Telemetry publisher | `sensor-publisher` published to authorized telemetry topic | PASS |
| Monitoring subscriber | Received telemetry message | PASS |
| Device admin | Read/write config and read telemetry behavior observed | PASS |
| Unauthorized topic write | Broker explicitly logged `Denied PUBLISH` | PASS |
| TLS transport | TLS listener on host-loopback port 8884 | Tested on isolated broker |
| CA validation | Corrected CA with CA Key Usage verified the server certificate | PASS |
| Hostname validation | `localhost` verified; incorrect hostname rejected | PASS |
| TLS protocol | TLS 1.2 explicitly verified; TLS 1.3 observed in default handshake | PASS |
| Host port exposure | Published ports bound to `127.0.0.1` | Host-loopback restricted |
| Container privileged mode | Disabled | Positive control |
| Runtime user | UID/GID `1000:1000` | Non-root |
| Config mount | Read-only | Positive control |
| Root filesystem | Writable | Hardening opportunity |
| Capability dropping | Not configured | Hardening opportunity |
| Resource limits | Memory, CPU, and PID limits not configured | Hardening opportunity |

## ACL interpretation

The isolated broker accepted authorized telemetry publication from
`sensor-publisher` and forwarded telemetry to `monitoring-subscriber`.

The `device-admin` identity successfully exercised its permitted config
read/write and telemetry read behavior. Attempts to publish outside its
authorized topic scope were denied, with an explicit `Denied PUBLISH`
broker log entry.

The monitoring subscriber's config subscription received a successful
SUBACK, but no config message was delivered. This is evidence of
non-delivery in the test, not proof that the broker denied the subscription.

## TLS interpretation

The initial test CA certificate contained `CA:TRUE` but lacked a Key Usage
extension. Python/OpenSSL rejected that CA certificate.

A corrected CA certificate was generated from the existing CA key pair,
with critical `CA:TRUE` and `keyCertSign,cRLSign` extensions. Its public key
matched the original CA certificate. The existing server certificate
validated successfully against the corrected CA and hostname `localhost`.

Positive and negative certificate checks were performed. MQTT telemetry
delivery over TLS succeeded, and the broker log explicitly recorded denial
of the unauthorized config publish over TLS.

## Risk interpretation

Authentication and authorization are separate controls. Password
authentication identifies a client; topic ACLs restrict which topics it
may publish to or subscribe to.

The isolated tests provide evidence for selected MQTT authentication,
authorization, and TLS behaviors. They do not establish that the
pre-existing broker has equivalent controls.

The isolated container still has a writable root filesystem, no configured
capability dropping, and no CPU, memory, or PID limits. These remain
hardening opportunities and should be evaluated in the isolated environment
before any change to protected infrastructure.

## Recommendations

1. Retain least-privilege topic ACLs and repeat tests when ACLs change.
2. Maintain a documented CA and server certificate lifecycle, including
   Key Usage, hostname validation, renewal, and trust-store handling.
3. Evaluate read-only root filesystem, capability dropping, and resource
   limits in a separate disposable test instance before applying them.
4. Continue to restrict test listeners to host loopback unless a separately
   approved network exposure is required.
5. Plan separate OT/ICS protocol and device assessments.
6. Plan mobile application security assessment using an approved test app.
7. Preserve test logs and validation artifacts without recording credentials
   or private key material.

## Scope limitations

- No live OT/ICS device or industrial control network was tested.
- No mobile application was tested.
- No production deployment, production penetration test, or independent
  certification was performed.
- The isolated test results must not be generalized to the protected broker
  or production systems.
