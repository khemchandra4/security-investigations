# Logging | A 58-second stop in the IdentitySync log

I initially recorded IIS and Windows directory services on the host. The collected directory export lists 14 users and 57 groups, but it is a snapshot. For the question of when identity synchronization was available, the service-state log is the stronger artifact.

| 19 February 2026, as logged | IdentitySync event |
| --- | --- |
| 06:00:00 | Stop requested |
| 06:00:05 | Entered STOPPED state |
| 06:01:00 | Start requested |
| 06:01:03 | Entered RUNNING state |

The entries in `Service_State.log` show that the service spent **58 seconds** between the recorded stopped and running states. Measuring from the two command timestamps would give 60 seconds and answer a different question. The log prints no timezone or requesting identity. To attribute the restart I would need the service-control audit events around this interval.

The log alone cannot tell me whether clients lost work. I would correlate the service-control audit record and application events before assigning cause or impact.

[All investigations](../README.md)
