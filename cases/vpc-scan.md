# VPC Flow Logs | One source, 100 destination ports

**Blue Team | AWS lab**

In my AWS VPC lab, a controlled scan produced **204 rejected flow records across 100 distinct destination ports** for one source and destination. The same query also returned lower-volume background traffic. The breadth of destination ports separated the controlled scan from the background traffic. The number of rejected records alone tells me little about intent.

![Athena results with 100 distinct ports and 204 rows for the leading pair](images/ports.png)

The second visible column in the cropped screenshot is labeled `total_attempts`. It counts flow records, not distinct connections. In the saved [SQL query](../detections/rejected_ports.sql), the equivalent columns are the third and fourth columns: `distinct_ports` and `rejected_records`.

## How the detection works

I used a threshold above three distinct ports during exploration. The saved rule uses a stricter threshold above 15.

The [SQL query](../detections/rejected_ports.sql) selects one UTC day of rejected VPC flow records, groups them by source and destination address, and returns pairs above 15 distinct destination ports. The first and last timestamps bound the observation window for each pair. Multiple records can describe traffic to the same port.

To check the detection locally, run this from the repository root with Python 3.

```sh
python detections/replay.py
```

## Why the loudest source disappeared

I built 75 rows in SQLite to check how the daily query behaves at its boundary. My first comparison was between the group with the most records and the one with the widest spread of ports.

| Source | Rows added | What survives the filters |
| --- | ---: | --- |
| `192.0.2.1` | 17 | Sixteen ports on the same destination. Port 16 appears twice. |
| `192.0.2.2` | 18 | Fifteen ports on the first destination and one on the second. One accepted flow and one next-day record fall outside the selection. |
| `192.0.2.3` | 40 | All forty rejects use port 22. |

I kept the grouping and threshold together when reading the SQL.

```sql
GROUP BY srcaddr, dstaddr
HAVING COUNT(DISTINCT dstport) > 15
```

The forty rejects produced one distinct port. The second source is the closer edge case. Grouping only by source would combine its fifteen ports on one destination with port 16 on a second destination, turning two below-threshold groups into a match. Keeping both addresses in `GROUP BY` scopes the rule to one target at a time.

Only the first pair survived. Its 17 records ran from epoch 1786579200 to 1786579217, a span of 17 seconds in the fixture. The replay checks the SQL against these invented records. The 204-row observation at the top comes from Athena.

## What the query detected

Only the synthetic pair with **16 distinct ports** crossed the strict threshold of 15. Forty rejects on one port stayed below it. That result confirmed that the query measured breadth per destination.

The live Athena result captured the controlled port sweep. It counted **204 rejected flow records across 100 ports** for one pair. The daily result retained the first and last timestamps. It could not show how the intervening records were distributed. The finding is a rejected sweep. None of those rows records an accepted connection.

[Blue Team](../README.md#blue-team)
