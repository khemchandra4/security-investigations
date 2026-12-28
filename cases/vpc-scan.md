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

The rule counts ports separately for each source and destination pair.

```sql
GROUP BY srcaddr, dstaddr
HAVING COUNT(DISTINCT dstport) > 15
```

The forty rejects produced one distinct port. The second source is the closer edge case. Grouping only by source would combine its fifteen ports on one destination with port 16 on a second destination, turning two below-threshold groups into a match. Keeping both addresses in `GROUP BY` scopes the rule to one target at a time.

The first pair was the only match in the replay. Its 17 records covered 16 distinct ports in 17 seconds.

In Athena, the **204 rejected flow records across 100 ports** showed the controlled sweep. I could see the first and last timestamps for the pair. The daily result gave me no timing for the intervening records and no evidence of an accepted connection.

[Blue Team](../README.md#blue-team)
