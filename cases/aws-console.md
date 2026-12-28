# AWS console sign-ins | The success just outside the alarm window

**Blue Team | AWS lab**

I configured a CloudWatch alarm for three failed console sign-ins in five minutes. Then I built [seven synthetic CloudTrail events](../detections/console-login/console-login.jsonl) to answer a question the alarm count couldn't resolve. Was one person having trouble signing in, or were several accounts involved?

## What the filter counts

```text
{ $.eventName = "ConsoleLogin" && $.responseElements.ConsoleLogin = "Failure" }
```

Every match contributes one to the metric. There is no identity dimension in this filter. Summing the metric collapses usernames and addresses into a single number.

## Running the comparison

From the repository root I ran `python detections/console-login/replay.py`.

```text
09:00 UTC | 3 failures | leo, mina, nora
09:10 UTC | 3 failures | sam
  09:15:09 UTC | sam success | same source: True
```

I used fixed five-minute UTC intervals in the simulation. The last failure for Sam was at 09:14:42. The success followed **27 seconds later**, nine seconds into the next interval. Filtering to the failed events alone would exclude it. Keeping the first time range and removing the failure filter would still miss it.

## Reconstructing the time boundary

I used the event timestamps in the [seven records](../detections/console-login/console-login.jsonl) so the upload time would have no effect. This is the arithmetic behind the fixed periods in my replay.

```python
from datetime import datetime, timedelta

for clock in ("09:14:42", "09:15:09"):
    t = datetime.fromisoformat("2026-12-01T" + clock + "+00:00")
    start = t.replace(minute=t.minute // 5 * 5, second=0)
    print(t.time(), start.time(), (start + timedelta(minutes=5)).time())
```

```text
09:14:42 09:10:00 09:15:00
09:15:09 09:15:00 09:20:00
```

The first period ends just before 09:15:00. The second begins at that exact instant. The [Python replay](../detections/console-login/replay.py) deliberately looks for the same username in the next period and compares the source IP. That narrow check reproduces this example. It would miss a success at 09:14:55, even though that would also follow the third failure. The second SPL search shows the account's full sequence across both periods, including any same-period successes.

## What changed the decision

In the first scenario, the three users recognised their attempts. In the second, Sam disputed the success. The event data establishes the order and matching source. The user's response supplies the reason to treat that success as suspicious.

The [Splunk exercise](../detections/console-login/README.md) gives the corresponding searches. The output here comes from the Python replay.

## Two decisions from the same alarm

I closed the first simulated alert as expected activity after all three owners confirmed their attempts. I escalated the second as suspected compromise. Sam disputed a successful sign-in from the same source at **09:15:09 UTC**, nine seconds into the next period. Restricting the review to the failed-login window would have excluded the most important event.

[Blue Team](../README.md#blue-team)
