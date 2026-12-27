# Triage note | Failed AWS console sign-ins

[Work the seven-event triage exercise](../detections/console-login/README.md) to compare a documented closure with a suspected compromise that needs escalation.

**Alert condition.** The lab counts CloudTrail events where `eventName` is `ConsoleLogin` and `responseElements.ConsoleLogin` is `Failure`. CloudWatch evaluates the sum over one five-minute period and alarms at three failures. The filter combines matching events across the monitored log group. Three people each mistyping a password could trigger the same alarm as repeated failures against one identity.

**First decision.** Open the matching events for the alarm period. Group them by identity and source, then look for a successful console login by the same identity immediately afterward. Inspect the source, user agent and available MFA context on that success. Ask the account owner whether the activity was expected.

**Handoff.** If the owner disputes a successful login, escalate with the UTC window, identity, relevant event IDs and subsequent CloudTrail activity. If the evidence ends at failed attempts, report the affected identities and frequency and keep the question of account access open.

My lab notes record a CloudWatch alarm configuration and no GuardDuty finding during observation. The exercise uses synthetic events to test the triage decision. It cannot verify live alarm delivery.

[All investigations](../README.md)
