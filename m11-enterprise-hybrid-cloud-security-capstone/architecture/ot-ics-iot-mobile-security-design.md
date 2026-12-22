# M11.09 OT/ICS, IoT and Mobile Security Integration Design

## 1. Objective

Integrate the existing M10 OT/ICS, IoT and mobile security assessment into the enterprise hybrid cloud capstone. Reuse the existing read-only assessment and validation evidence without modifying the Mosquitto container or probing production OT/ICS systems.

## 2. Enterprise IT/OT Security Architecture

Proposed security zones:
- Enterprise IT zone: workforce systems, enterprise applications and identity services.
- OT/ICS zone: industrial control systems and operational technology assets.
- IoT zone: sensors, gateways and MQTT-connected devices.
- Security monitoring zone: approved log collection, monitoring and incident response.
- Remote administration zone: controlled and authenticated administrative access.

Recommended boundaries:
- Separate IT, OT and IoT networks.
- Permit only documented business-required communication.
- Restrict remote administration through approved access gateways.
- Monitor cross-zone connections.
- Avoid direct exposure of industrial control systems to public networks.

This is a reference architecture. No production OT/ICS network was inspected or changed.

## 3. Existing MQTT Security Assessment

The M10 read-only assessment recorded:
- Anonymous access disabled.
- Password file configured with owner-only permissions (0600).
- Persistence enabled.
- Listener port 1883.
- Host binding restricted to 127.0.0.1:1883.
- No ACL directive found in inspected configuration.
- No TLS certificate configuration found in inspected configuration.
- Container privileged mode disabled.
- Read-only root filesystem not enabled.
- Capability dropping not configured.
- Healthcheck not configured.

Authentication and topic authorization are separate controls. A configured password file does not establish that least-privilege topic ACLs are enforced.

## 4. MQTT Validation Results

An anonymous MQTT connection test was performed against the local loopback listener.

- Credentials used: none.
- Publish or subscribe: not performed.
- Container modified: false.
- MQTT CONNACK return code: 5.
- Result: anonymous connection rejected — PASS.

The test demonstrates rejection of an anonymous connection only. It does not independently validate password authentication, topic ACL behavior or TLS negotiation.

## 5. MQTT Topic Authorization Design

The M10 reference ACL design defines separate identities:
- sensor-publisher: publish to its assigned telemetry topic.
- monitoring-subscriber: subscribe to permitted telemetry topics.
- device-admin: access only explicitly assigned configuration and telemetry topics.

Design principles:
- Separate publisher, subscriber and administrator identities.
- Avoid shared credentials across devices.
- Grant minimum required topic permissions.
- Separate administrative topics from telemetry topics.
- Protect credentials and rotate them through an approved process.

The ACL is design-only. It was not applied to the existing broker and its authorization behavior remains untested.

## 6. Secure IoT Communication

Recommended controls:
- Use TLS-protected MQTT communication with managed certificates.
- Enforce per-device authentication and topic-level authorization.
- Restrict broker access to approved network zones.
- Monitor connection failures and unusual topic access.
- Maintain configuration integrity and broker health monitoring.
- Separate test and production device identities.

TLS and topic-level authorization are not evidenced as implemented in the inspected M10 configuration.

## 7. OT/ICS Security Controls

Proposed controls:
- Maintain an asset inventory and ownership register.
- Segment industrial control networks from enterprise IT.
- Restrict engineering workstation and remote vendor access.
- Use approved maintenance windows and change control.
- Monitor control-system access and configuration changes.
- Preserve availability and safety requirements when planning security changes.
- Validate proposed controls in an isolated environment before production use.

No live OT/ICS devices or external industrial networks were tested.

## 8. Mobile Application Security

The M10 mobile assessment plan covers:
- Authentication and session management.
- Authorization and resource access.
- Local data storage and sensitive information exposure.
- Cryptography and TLS communication.
- Android and iOS permissions and exported components.
- Logging and backup behavior.
- Application signing, integrity and update mechanisms.

The documented approach requires authorized test applications, isolated devices or emulators, synthetic accounts and non-sensitive test data.

No real mobile application, personal device, account or private data was tested. The assessment plan is not proof of application security or compliance.

## 9. Security Monitoring and Incident Response Integration

Recommended telemetry:
- MQTT broker authentication and connection events.
- Topic authorization denials.
- Broker configuration and service health changes.
- Approved OT/ICS gateway and network security events.
- IoT device connection anomalies.
- Mobile application security events where lawful and available.

Forward approved security events to the enterprise SOC/SIEM. Apply data minimization and avoid collecting unnecessary personal or sensitive operational information.

These integrations are proposed and have not been validated as production telemetry sources.

## 10. Current Limitations

- Existing Mosquitto container and mounted configuration were not modified.
- MQTT password authentication was not independently tested.
- MQTT topic ACL behavior was not tested.
- TLS was not evidenced in the inspected configuration.
- Container read-only root filesystem, capability dropping and healthcheck are not configured.
- No live OT/ICS device or production industrial network was tested.
- No real mobile application was tested.
- No credentials or private keys were recorded.
- The anonymous connection test does not establish overall MQTT security.

## 11. Acceptance Criteria

- IT, OT and IoT trust zones are defined.
- MQTT configuration observations and anonymous connection test are documented.
- ACL and TLS gaps are explicit.
- Secure MQTT and device identity controls are proposed.
- OT/ICS access and segmentation controls are documented.
- Mobile security assessment scope and limitations are recorded.
- SOC/SIEM telemetry integration requirements are identified.
- Existing M10 resources remain unchanged.
