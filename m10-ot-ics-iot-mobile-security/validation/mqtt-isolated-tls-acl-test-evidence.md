# M10 Isolated MQTT TLS and ACL Test Evidence

## Scope

Validation was performed against the dedicated isolated Docker broker
`m10-mqtt-isolated-test`, using host-loopback listeners:

- MQTT: `127.0.0.1:1884`
- MQTT over TLS: `127.0.0.1:8884`

The pre-existing `m10-mosquitto` broker and other project infrastructure
were not modified.

Only synthetic test payloads were used. Passwords and private key contents
were not recorded in test evidence.

## Authentication and topic authorization

Dedicated MQTT identities were used:

- `sensor-publisher`
- `monitoring-subscriber`
- `device-admin`

Observed results:

| Test | Result | Evidence |
|---|---|---|
| Anonymous MQTT connection | PASS | Existing anonymous connection test returned CONNACK code 5 |
| Authenticated subscriber connection | PASS | MQTT CONNACK success and SUBACK observed |
| Sensor telemetry publish | PASS | Broker accepted telemetry PUBLISH |
| Subscriber telemetry delivery | PASS | Subscriber received synthetic telemetry |
| Device-admin config read/write | PASS | Config message received; broker accepted authorized config PUBLISH |
| Device-admin telemetry read | PASS | Telemetry message received |
| Device-admin unauthorized topic write | PASS | Broker log recorded `Denied PUBLISH` for `devices/sensor-02/config` |
| Monitoring subscriber config delivery | NOT OBSERVED | No config message received; SUBACK success means subscription denial was not proven |

## TLS validation

The initial CA certificate had `CA:TRUE` but no Key Usage extension.
Python/OpenSSL rejected it with:
`CA cert does not include key usage extension`.

A corrected CA certificate was generated from the existing CA private key,
preserving the same CA public key. The corrected certificate includes:

- Critical Basic Constraints: `CA:TRUE`
- Critical Key Usage: `Certificate Sign, CRL Sign`

The server certificate chain and hostname were verified successfully with
the corrected CA certificate.

Observed TLS checks:

| Test | Result |
|---|---|
| Correct CA and hostname `localhost` | PASS |
| Incorrect CA | PASS - rejected |
| Incorrect hostname | PASS - rejected |
| Explicit TLS 1.2 handshake | PASS |
| Default handshake negotiated TLS 1.3 | PASS |
| MQTT telemetry delivery over TLS | PASS |
| Unauthorized config publish over TLS | PASS - broker log recorded denial |

The TLS MQTT subscriber received:
`devices/sensor-01/telemetry => M10-TLS-TELEMETRY-TEST`

The broker log recorded:
`Denied PUBLISH` for `devices/sensor-01/config` from the TLS test
`sensor-publisher` client.

The broker log also recorded successful telemetry forwarding to the TLS
subscriber.

## Container inspection

Read-only Docker inspection showed:

| Property | Observation |
|---|---|
| Image | `eclipse-mosquitto:2.0` |
| Runtime user | `1000:1000` |
| Privileged | false |
| Config bind mount | Read-only |
| Root filesystem | Writable |
| CapDrop | Not configured |
| Resource limits | Not configured |
| Network mode | bridge |
| Published ports | Host loopback only |
| Restart policy | no |
| Runtime state | running |
| OOMKilled | false |
| Restart count | 0 |

Observed permissions:

- Config directory: `0750`
- Data directory: `0755`
- Password file: `0640`
- ACL file: `0640`
- Server private key: `0640`
- CA private key: `0600`

## Limitations and residual risks

1. Results apply only to the isolated test broker.
2. Monitoring subscriber config subscription returned SUBACK success.
   The test established non-delivery, not subscription denial.
3. Container hardening remains incomplete: writable root filesystem,
   no capability dropping, and no CPU, memory, or PID limits.
4. No live OT/ICS equipment or industrial protocol environment was tested.
5. No mobile application was tested.
6. No production deployment or independent security certification was
   performed.

## Conclusion

Isolated MQTT authentication, selected topic ACL behavior, TLS certificate
validation, MQTT-over-TLS telemetry delivery, and unauthorized publish
denial were evidenced.

M10 remains partially validated. RR-10 remains open pending additional
container hardening, OT/ICS and mobile assessments, and any further
acceptance criteria required by the project.
