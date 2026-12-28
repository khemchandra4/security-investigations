# Two AWS sign-in alarms, two triage decisions

**Blue Team | CloudTrail simulation**

This simulation uses seven synthetic CloudTrail-shaped records. Both alerts meet the lab configuration of three failed console logins in one fixed five-minute period. The same rule can require different actions depending on which identities contributed and what happened afterward.

## Replay both alert windows

From the repository root, run `python detections/console-login/replay.py`. The script groups failures into fixed five-minute UTC windows and follows each affected identity across the boundary. The disputed success occurs nine seconds into the next period.

## Example Splunk searches

The Splunk queries below have not been run in Splunk. Running `python detections/console-login/replay.py` from the repository root produces:

```text
09:00 UTC | 3 failures | leo, mina, nora
09:10 UTC | 3 failures | sam
  09:15:09 UTC | sam success | same source: True
```

Upload [console-login.jsonl](console-login.jsonl) as newline-delimited JSON into a lab index. In the input preview, verify seven events with one JSON object per event. Use the All time picker. Replace `YOUR_LAB_INDEX` with your index name and adjust the source filename filter if you renamed the file. The first search groups events by their recorded UTC epoch time even if ingestion used a different timestamp.

```spl
index=YOUR_LAB_INDEX source="*console-login.jsonl"
| spath path=eventName output=operation
| spath path=responseElements.ConsoleLogin output=result
| spath path=userIdentity.userName output=account
| spath path=eventTime output=utc
| search operation=ConsoleLogin result=Failure
| eval window_epoch=floor(strptime(substr(utc,1,19)."+0000","%Y-%m-%dT%H:%M:%S%z")/300)*300
| stats count as failures dc(account) as identities values(account) as accounts by window_epoch
| where failures>=3
| sort 0 window_epoch
```

Then pivot on the account across the period boundary to check for success after the alert.

```spl
index=YOUR_LAB_INDEX source="*console-login.jsonl"
| spath path=userIdentity.userName output=account
| spath path=eventTime output=utc
| spath path=eventName output=operation
| spath path=responseElements.ConsoleLogin output=result
| spath path=sourceIPAddress output=source_ip
| spath path=eventID output=id
| search account=sam operation=ConsoleLogin
| sort 0 utc
| table utc account result source_ip id
```

## Simulated tickets

| | Case A | Case B |
| --- | --- | --- |
| Alert window, 1 Dec 2026 UTC | 09:00 to before 09:05 | 09:10 to before 09:15 |
| Event evidence | IDs ending 001–003 show one failure each for nora, leo and mina from three source addresses. | IDs ending 004–006 show three failures for sam from one address. ID ending 007 shows success from that address at 09:15:09, in the next period. |
| Context supplied by the exercise | All three owners confirmed their attempts. | Sam reported the source was unfamiliar and disputed the successful sign-in. |
| Decision | Low priority. Close as expected user activity after recording the three confirmations. The rule fired as configured. | High priority. Escalate suspected account compromise to identity incident response. The disputed success gives urgency. Downstream activity and impact remain unknown. |
| Handoff | L1 records the source checks and owner confirmations in the closure note. | L2 should review subsequent CloudTrail events and coordinate session containment with the identity owner. Record the outcome before closure. |

The owner responses are scenario inputs supplied separately from the events. No containment action was performed. The Python replay verifies the event sequence only.
