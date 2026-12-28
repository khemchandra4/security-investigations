# VPC Flow Logs | One source, 100 destination ports

In my AWS VPC lab, a controlled scan produced **204 rejected flow records across 100 distinct destination ports** for one source and destination. The same query also returned lower-volume background traffic. I would investigate the first pair because of the range of ports it contacted. The number of rejected records alone tells me little about intent.

![Athena results with 100 distinct ports and 204 rows for the leading pair](images/ports.png)

The second column in the original results is labelled `total_attempts`. It counts flow records, so the number of separate connections is unknown.

## How the detection works

I used a threshold above three distinct ports during exploration. The saved rule uses a stricter threshold above 15.

The [SQL query](../detections/rejected_ports.sql) selects one UTC day of rejected VPC flow records, groups them by source and destination address, and returns pairs above 15 distinct destination ports. The first and last timestamps show how widely the activity was spread across that day. Multiple records can describe traffic to the same port.

To check the detection locally, run this from the repository root with Python 3.

```sh
python detections/replay.py
```

The replay uses synthetic records in SQLite and runs the [linked query](../detections/rejected_ports.sql). One pair reaches 16 rejected ports and appears in the results. Another reaches exactly 15. Repeated rejects on a single port, accepted flows, and traffic from another day all stay below the threshold or outside the filter. The replay checks the rule independently of the historical AWS measurement.

## Why a full day can hide the pattern

The same daily count could describe a short burst or a series of unrelated connections spread over hours. The first and last timestamps bound the interval, but say little about the distribution inside it. Grouping by five-minute periods would separate a single burst from repeated activity. An accepted flow to SSH would justify checking the host authentication log. It would take a successful authentication event to report a login.

[All investigations](../README.md)
