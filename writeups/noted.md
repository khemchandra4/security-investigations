# Noted | Recovering a file timeline from editor history

In this Sherlock I worked from traces left by a developer's editor. I recorded where I looked for the AWS operations script, which Java source file the editor had open, and how I got its modification time.

| Question | Where I looked | What I could establish |
| --- | --- | --- |
| Which script appeared in the editor? | File history in `config.xml` | A history entry identified the AWS operations script. Opening a file and running it are separate events. |
| What was the Java source file? | The saved filename in `session.xml` | The editor had a session entry for `LootAndPurge.java` on the desktop. |
| What data archive did the program name? | A timestamped editor backup of the Java source | The code named `Forela-Dev-Data.zip`. That gives an investigator a filename to search for in transfer logs. |
| When was the source last modified? | Low and high modification-time fields in `session.xml` | Combining the two fields gives **24 July 2023, 09:53:23 UTC**, to the second. |

The tricky part was the low word of the Windows timestamp. My notes recorded it as `-1354503710`, with high word `31047188`. Reading the low word as unsigned before joining the two reproduces the time above. It dates the source file. My notes provide no matching transfer record for the archive.

## Further reading

[GDSC BPDC workshop](https://gdscbpdc.github.io/2023-2024/Workshops/04_Hacking_101_%28HTB_Workshop%29/)

[All investigations](../README.md)
