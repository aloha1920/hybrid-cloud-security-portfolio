# M10 — OT/ICS, IoT & Mobile Security

## Objective
Assess operational technology, industrial control systems, IoT communications, and mobile security risks using safe, isolated analysis.

## Scope
- Review the existing local Mosquitto MQTT broker without changing its configuration.
- Assess MQTT authentication, authorization, transport encryption, persistence, and container security.
- Develop OT/ICS threat-model and network-segmentation documentation.
- Document mobile security assessment requirements and safe validation methods.

## Initial MQTT assessment
- Anonymous access is disabled.
- A password file is configured and has owner-only permissions (0600).
- Persistence is enabled.
- The broker uses listener port 1883, published only on host loopback.
- No ACL directive or TLS certificate configuration was found in the inspected configuration files.
- Container hardening controls such as read-only root filesystem, capability dropping, and healthcheck are not configured.

## Safety
The existing `m10-mosquitto` container and its mounted configuration, data, and logs are out of scope for modification. No production OT/ICS devices or external networks will be probed. No credentials or private keys will be committed.

## Limitations
The initial assessment is based on static configuration and Docker metadata inspection. MQTT authorization behavior, TLS negotiation, OT/ICS device security, and mobile application behavior require separate validation.
