# Logging | A 58-second restart interval in the IdentitySync log

**Blue Team | HTB Machine | Windows service logs**

I had IIS and Windows directory snapshots from this host (14 users and 57 groups), though those files are static exports. To establish when identity synchronization was actually down, I used `Service_State.log`.

| 19 February 2026, as logged | IdentitySync event |
| --- | --- |
| 06:00:00 | Stop requested |
| 06:00:05 | Entered STOPPED state |
| 06:01:00 | Start requested |
| 06:01:03 | Entered RUNNING state |

## How long was the service down?

Subtracting the stop and start command times gives a minute. Breaking the sequence into state transitions gives three different answers.

- **60 seconds** between the two commands.
- **55 seconds** from entering STOPPED until the start request.
- **58 seconds** between STOPPED and RUNNING, including three seconds spent starting.

The stop request took five seconds to take effect. Measuring the whole operation from the first request to the final state gives 63 seconds. Only the 58-second interval uses observed states at both ends.

## A date that could not exist

I opened `IdentitySync_Trace_20260219.log` expecting to see the same restart. The last timestamp was in March. I pulled the [timestamp prefixes in file order](../evidence/logging-dates.txt) and counted them before joining anything to the service log.

```python
from collections import Counter
from datetime import date
from pathlib import Path

times = Path("evidence/logging-dates.txt").read_text().splitlines()
for day, count in sorted(Counter(t[:10] for t in times).items()):
    try:
        date.fromisoformat(day)
    except ValueError:
        print(day, count, "invalid")
        continue
    print(day, count)
```

```text
2026-02-09 11
2026-02-10 3
2026-02-11 7
2026-02-19 29
2026-02-29 7 invalid
2026-03-09 16
```

2026 has no February 29. Seven timestamped lines would fail a strict date parse. I kept those rows separate because silently moving them to March 1 would invent a date. The 73 timestamped lines also explain why the trace's 80 physical lines made a poor event count. Seven lines continued an earlier message.

## Did a scheduled sync run during the restart?

The trace contains **11 lines** announcing a sync for `2026-02-19 06:00:00`: six prefixed `2026-02-19`, two prefixed `2026-02-11`, two prefixed with the invalid date `2026-02-29`, and one prefixed `2026-03-09`. On February 19 itself, comparing full lines (process ID, thread, and message) showed all six were identical down to the scheduling timestamp `03:15:00.448`. The same repetition affected the heartbeat messages.

I checked the February 19 repetition pattern against the timestamp extract, keeping file order until after filtering on the leading date. A date inside a message can refer to a future job.

```python
from collections import Counter
from pathlib import Path

times = Path("evidence/logging-dates.txt").read_text().splitlines()
day = [t for t in times if t.startswith("2026-02-19 ")]
print(len(day), len(set(day)))
for stamp, count in sorted(Counter(day).items()):
    if count > 1:
        print(stamp[11:], count)
```

```text
29 8
03:05:00.005 7
03:05:01.210 6
03:10:00.005 6
03:15:00.448 6
```

The four repeated timestamps account for 25 of the 29 lines. Comparing the full source lines also gave eight distinct entries for that date. I kept the repetitions in the extract because the trace does not explain how they arose.

The last distinct entry by time **on February 19** is the scheduling message. It precedes the stop request by **2 hours 44 minutes 59.552 seconds**. I could place the planned job at the boundary of the restart, but I found no job-start or completion record there. The five seconds between the command and STOPPED leave room for a job to have started.

The independent heartbeat file had four entries on February 19, the last at 03:00:01. That left the 06:00 restart outside its coverage.

## Verdict

IdentitySync returned to RUNNING at 06:01:03 **58 seconds after entering STOPPED**, including the three seconds from the start request to RUNNING. Across the trace, 11 lines (six dated February 19) reference that single `06:00:00` scheduled time. Counting them as separate failed jobs would turn duplicate scheduling messages into invented execution results.

[Read the directory analysis for this machine](logging-ad.md) | [Blue Team](../README.md#blue-team)
