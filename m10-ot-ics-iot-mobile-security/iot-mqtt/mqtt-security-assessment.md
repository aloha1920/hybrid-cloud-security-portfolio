# MQTT Security Assessment

## Observed controls
| Control | Observation | Assessment |
|---|---|---|
| Anonymous access | `allow_anonymous false` | Configured |
| Password authentication | `password_file` configured | Configured; authentication behavior not yet tested |
| Password file permissions | `0600` | Owner-only access |
| Topic authorization | No `acl_file` directive found | Review required |
| Transport encryption | No TLS certificate directives found | TLS not evidenced |
| Listener | Port 1883 | Non-TLS listener in inspected configuration |
| Persistence | Enabled | Configured |
| Host port exposure | `127.0.0.1:1883` | Host-loopback restricted |
| Container privileged mode | Disabled | Positive control |
| Read-only root filesystem | Disabled | Hardening opportunity |
| Capability dropping | Not configured | Hardening opportunity |
| Healthcheck | Not configured | Monitoring opportunity |

## Risk interpretation
Authentication and authorization are separate controls. Password authentication identifies a client; topic ACLs restrict which topics it may publish to or subscribe to. The absence of an ACL directive in the inspected configuration means topic-level restrictions have not been evidenced.

The broker listener uses port 1883 and no TLS configuration was found in the inspected files. MQTT traffic encryption is therefore not evidenced. Host loopback binding reduces remote reachability through the published host port but does not provide transport encryption.

## Recommendations
1. Define least-privilege topic ACLs for separate publisher and subscriber identities.
2. Plan a TLS-enabled listener with certificate lifecycle management.
3. Evaluate container hardening in a separate test instance before any change to the existing broker.
4. Add health monitoring and configuration integrity checks.
5. Validate authentication and authorization with dedicated test identities in an isolated broker lab.

## Scope limitation
This is a read-only assessment of the existing local lab. No broker configuration, credentials, data, logs, or running container were modified.
