# M07 Incident Response Runbook

## Purpose
Provide a repeatable triage workflow for security events observed in the M07 lab.

## 1. Initial validation
1. Record the alert or query, timestamp, namespace, Pod, and matching log lines.
2. Confirm whether the event is synthetic or from a real configured source.
3. Check the relevant Pod status and recent logs.
4. Preserve the original evidence files without editing their contents.

## 2. SSH authentication failure triage
1. Review the source IP, username, attempt count, and timestamps.
2. Determine whether the events are simulator output or genuine Linux authentication records.
3. For genuine events, correlate with host authentication logs and approved access records.
4. Escalate repeated unexplained failures according to the organization's incident process.

## 3. Sudo activity triage
1. Identify the account and command.
2. Verify whether the activity was authorized and expected.
3. Correlate with change records and relevant host audit logs.
4. Escalate unexplained privilege use.

## 4. Kubernetes unauthorized-access triage
1. Record the identity, verb, resource, namespace, and response code.
2. Verify the event against Kubernetes API audit logs.
3. Review relevant RBAC permissions and recent access changes.
4. Escalate unexplained access attempts involving sensitive resources.

## 5. Evidence handling
- Preserve timestamps and original log content.
- Record the query used, time range, and result count.
- Restrict access to evidence according to organizational policy.
- Do not treat synthetic lab events as evidence of a real incident.

## 6. Closure
Document the findings, validation performed, limitations, and follow-up actions. This runbook is a lab exercise and does not replace an approved production incident-response procedure.
