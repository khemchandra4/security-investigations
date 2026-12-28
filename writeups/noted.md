# Noted | Recovering a file timeline from editor history

In this Sherlock I worked from traces left by a developer's editor. The GDSC BPDC workshop also identifies the saved editor session as the source for the file path. I recorded where I looked for the AWS operations script, which Java source file the editor had open, and how I got its modification time.

| Question | Where I looked | What I could establish |
| --- | --- | --- |
| Which script appeared in the editor? | File history in `config.xml` | A history entry identified the AWS operations script. Opening a file and running it are separate events. |
| What was the Java source file? | The saved filename in `session.xml` | The editor had a session entry for `LootAndPurge.java` on the desktop. |
| What data archive did the program name? | A timestamped editor backup of the Java source | The code named `Forela-Dev-Data.zip`. That gives an investigator a filename to search for in transfer logs. |
| When was the source last modified? | Low and high modification-time fields in `session.xml` | Combining the two fields gives **24 July 2023, 09:53:23 UTC**, to the second. |

The tricky part was the low word of the Windows timestamp. My notes recorded it as `-1354503710`, with high word `31047188`. Reading the low word as unsigned before joining the two reproduces the time above. It dates the source file. My notes provide no matching transfer record for the archive.

## Reconstructing the timestamp

Windows FILETIME counts 100-nanosecond ticks from 1601 UTC. I needed the two 32-bit words to behave like unsigned fields. In Python, shifting the high word and OR-ing a negative low word directly would propagate its sign bits.

```python
from datetime import datetime, timedelta, timezone

high, low = 31047188, -1354503710
ticks = (high << 32) | (low & 0xffffffff)
epoch = datetime(1601, 1, 1, tzinfo=timezone.utc)
print(epoch + timedelta(microseconds=ticks // 10))
```

The mask preserves the low word's bits and gives **2,940,463,586**. The conversion gives `2023-07-24 09:53:23.322723+00:00` to microsecond precision. That let me place the editor's file timestamp alongside the file history. A reference to the archive inside the source still leaves execution and transfer as separate events.

[All investigations](../README.md)
