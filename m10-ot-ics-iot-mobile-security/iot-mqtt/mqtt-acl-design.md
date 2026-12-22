# MQTT Topic Authorization Design

## Objective
Apply least-privilege topic authorization so each MQTT identity can access only required topics.

## Reference identities

| Identity | Allowed operation | Topic |
|---|---|---|
| sensor-publisher | Publish | `devices/sensor-01/telemetry` |
| monitoring-subscriber | Subscribe | `devices/+/telemetry` |
| device-admin | Publish and subscribe | `devices/sensor-01/config` |
| device-admin | Subscribe | `devices/sensor-01/telemetry` |

## Design principles
- Use separate identities for publishers, subscribers, and administrators.
- Avoid shared credentials across devices.
- Grant only minimum required topic permissions.
- Keep administrative topics separate from telemetry topics.
- Protect credentials and rotate them through an approved process.
- Test permitted and denied operations in an isolated broker.

## Validation cases
1. Sensor publisher can publish to its assigned telemetry topic.
2. Sensor publisher cannot publish to another device topic.
3. Monitoring subscriber can read permitted telemetry topics.
4. Monitoring subscriber cannot publish or access configuration topics.
5. Device administrator can access only explicitly assigned topics.

## Safety and limitations
This is a reference policy, not applied to the existing `m10-mosquitto` container. No credentials were created or recorded. Actual authorization behavior remains untested.
