# AWS console sign-ins | The success just outside the alarm window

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

## What changed the decision

In the first scenario, the three users recognised their attempts. In the second, Sam disputed the success. The event data establishes the order and matching source. The user's response supplies the reason to treat that success as suspicious.

The [Splunk exercise](../detections/console-login/README.md) gives the corresponding searches. The output here comes from the Python replay.
