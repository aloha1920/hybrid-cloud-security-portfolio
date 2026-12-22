# OT/ICS Security Architecture and Threat Model

## 1. Objective
Define a secure reference architecture for an industrial environment containing enterprise IT, an industrial DMZ, supervisory systems, control systems, and field devices.

## 2. Reference architecture

```text
+------------------------------+
| Enterprise IT Network        |
| Business apps, identity, SOC |
+--------------+---------------+
               |
       Controlled firewall
               |
+--------------v---------------+
| Industrial DMZ               |
| Secure gateways, jump hosts, |
| update staging, log relay    |
+--------------+---------------+
               |
       OT boundary firewall
               |
+--------------v---------------+
| Supervisory Zone             |
| SCADA servers, historians,   |
| engineering workstations     |
+--------------+---------------+
               |
       Restricted conduits
               |
+--------------v---------------+
| Control Zone                  |
| PLCs, controllers, RTUs       |
+--------------+---------------+
               |
+--------------v---------------+
| Field / Process Zone          |
| Sensors, actuators, devices   |
+------------------------------+
3. Security zones and controls
Zone	Main assets	Security controls
Enterprise IT	Business systems, identity, SOC	MFA, endpoint protection, monitoring
Industrial DMZ	Jump hosts, gateways, update staging	Firewall allowlists, MFA, session logging
Supervisory	SCADA, historians, engineering workstations	Dedicated accounts, application allowlisting, backups
Control	PLCs, RTUs, controllers	Restricted management access, change control
Field / Process	Sensors and actuators	Physical protection, device inventory, secure protocols where supported
4. Threat model
Threat	Potential impact	Recommended mitigation
Ransomware from IT reaching OT	Loss of visibility or operational disruption	IT/OT segmentation, controlled DMZ, tested recovery
Unauthorized engineering access	Unsafe or unauthorized control changes	MFA at jump hosts, least privilege, approval workflow
Compromised IoT device	Lateral movement or data manipulation	Device identity, network isolation, firmware management
Unauthenticated or excessive protocol access	Unauthorized commands or data disclosure	Protocol allowlists, authentication, authorization
Malicious or unsafe firmware update	Device compromise or operational failure	Signed firmware, trusted update process, rollback plan
Loss of monitoring	Delayed incident detection	Independent OT monitoring and protected log forwarding
Insider misuse	Unauthorized configuration changes	Separation of duties, session logging, periodic access review
5. Network segmentation principles
- Separate enterprise IT, industrial DMZ, supervisory, control, and field networks.
- Deny inter-zone traffic by default.
- Permit only documented source, destination, protocol, and port combinations.
- Use controlled jump hosts for administrative access.
- Do not expose PLCs or controllers directly to the internet.
- Monitor approved conduits and record configuration changes.
- Do not use the enterprise network as an unrestricted route into control systems.
6. Safety and resilience requirements
- Safety and availability take priority over unapproved security experiments.
- Changes to production controllers require formal engineering approval and a tested rollback plan.
- Maintain offline or isolated backups of critical configurations.
- Validate recovery procedures without connecting to live process equipment.
- Coordinate security monitoring with operational personnel.
7. M10 lab scope and limitations
This is a reference design and tabletop threat model only. No real PLC, SCADA, RTU, industrial network, or process equipment was accessed. No live OT traffic was generated or modified. The design does not establish compliance or production readiness.
