# Two AWS sign-in alarms, two triage decisions

**Blue Team | CloudTrail simulation**

I used seven synthetic CloudTrail events to test a lab alarm for three failed console logins in a fixed five-minute period. In the first window, three users failed once each. In the second, Sam failed three times and then signed in.

## Replay both alert windows

From the repository root, run `python detections/console-login/replay.py`. The script groups failures into fixed five-minute UTC windows and follows each affected identity across the boundary. The disputed success occurs nine seconds into the next period.

```text
09:00 UTC | 3 failures | leo, mina, nora
09:10 UTC | 3 failures | sam
  09:15:09 UTC | sam success | same source: True
```

## Simulated tickets

| | Case A | Case B |
| --- | --- | --- |
| Alert window, 1 Dec 2026 UTC | 09:00 to before 09:05 | 09:10 to before 09:15 |
| Event evidence | IDs ending 001–003 show one failure each for nora, leo and mina from three source addresses. | IDs ending 004–006 show three failures for sam from one address. ID ending 007 shows success from that address at 09:15:09, in the next period. |
| Context supplied by the exercise | All three owners confirmed their attempts. | Sam reported the source was unfamiliar and disputed the successful sign-in. |
| Decision | Low priority. Close as expected user activity after recording the three confirmations. The rule fired as configured. | High priority. Sam disputed the successful sign-in, so escalate suspected account compromise to identity incident response. Subsequent activity and impact remain unknown. |
| Handoff | L1 records the source checks and owner confirmations in the closure note. | L2 should review subsequent CloudTrail events and coordinate session containment with the identity owner. Record the outcome before closure. |

The owner responses are scenario inputs supplied separately from the events. No containment action was performed. The Python replay verifies the event sequence only.
