# Noted | Recovering a file timeline from editor history

**Blue Team | HTB Sherlock**

In this Sherlock I worked from traces left by a developer's editor. Two times appeared to describe the same Java file. The backup name read `14:53:32`, while the saved session pointed to `09:53:23` UTC. I traced each timestamp back to the field that produced it.

| Question | Where I looked | What I could establish |
| --- | --- | --- |
| Which script appeared in the editor? | File history in `config.xml` | A history entry pointed to `Documents\Dev_Ops\AWS_objects migration.pl` under the user profile. Opening a file and running it are separate events. |
| What was the Java source file? | The saved filename in `session.xml` | The editor had a session entry for `LootAndPurge.java` on the desktop. |
| What data archive did the program name? | A timestamped editor backup of the Java source | The code named `Forela-Dev-Data.zip`. That gives an investigator a filename to search for in transfer logs. |
| When was the source last modified? | Low and high modification-time fields in `session.xml` | Combining the two fields gives **24 July 2023, 09:53:23 UTC**, to the second. |

The tricky part was the low word of the Windows timestamp. I recorded `originalFileLastModifTimestamp="-1354503710"` and `originalFileLastModifTimestampHigh="31047188"` from the Java file entry. Reading the low word as unsigned before joining the two reproduces the time above. It dates the source file. My notes provide no matching transfer record for the archive.

## Reconstructing the timestamp

Windows FILETIME counts 100-nanosecond ticks from 1601 UTC. I needed the two 32-bit words to behave like unsigned fields. In Python, shifting the high word and OR-ing a negative low word directly would propagate its sign bits.

```python
from datetime import datetime, timedelta, timezone

high, low = 31047188, -1354503710
ticks = (high << 32) | (low & 0xffffffff)
epoch = datetime(1601, 1, 1, tzinfo=timezone.utc)
print(epoch + timedelta(microseconds=ticks // 10))
```

The mask preserves the low word's bits and gives **2,940,463,586**. The conversion gives `2023-07-24 09:53:23.322723+00:00` to microsecond precision. The full value is 133,346,660,033,227,234 ticks. Integer division discarded four ticks (0.4 microseconds).

## Could the backup have followed seconds later?

The backup was named `LootAndPurge.java@2023-07-24_145332`. Its basename links it to the session entry. Its suffix has no UTC offset. I tested how much that missing field changes the sequence.

```python
from datetime import datetime, timedelta, timezone

high, low = 31047188, -1354503710
ticks = (high << 32) | (low & 0xffffffff)
epoch = datetime(1601, 1, 1, tzinfo=timezone.utc)
modified = epoch + timedelta(microseconds=ticks // 10)
suffix = "2023-07-24_145332"
wall_time = datetime.strptime(suffix, "%Y-%m-%d_%H%M%S")
for offset in (0, 5):
    zone = timezone(timedelta(hours=offset))
    print(offset, wall_time.replace(tzinfo=zone) - modified)
```

| Assumed backup timezone | Backup time in UTC | Gap after source modification |
| --- | --- | --- |
| UTC | 14:53:32 | 5 h 00 min 08.677277 s |
| UTC+05:00 | 09:53:32 | 8.677277 s |

I chose the second offset to test the five-hour difference. The filename only records whole seconds, and neither field establishes the workstation's timezone.

## The event I could date

The reconstructed FILETIME places the Java source modification at **2023-07-24 09:53:23.322723 UTC**. The code names `Forela-Dev-Data.zip` as its intended output. The editor preserved the source and its modification time. Neither timestamp records a completed archive or a transfer.

[Blue Team](../README.md#blue-team)
