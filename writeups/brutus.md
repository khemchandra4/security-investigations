# Brutus | Two SSH authentications and one interactive session

In this guided Sherlock I compared the timeline in the Cyberjunkie and Sebh24 walkthrough with 0xdf's analysis. The question that changed how I read the incident was when a person actually started using a terminal.

## Rebuilding the sequence

| Time | Source | Event | Elapsed |
| --- | --- | --- | ---: |
| 06:31:40 | auth.log | First successful password authentication | 0 s |
| 06:32:44 | auth.log | Another successful authentication | 64 s |
| 06:32:45 | wtmp | Interactive terminal session recorded | 65 s |

The first success and the terminal record are **65 seconds apart**. The second success is only a second before the terminal event. Treating the first accepted password as the start of interactive work would move that part of the timeline back by more than a minute.

## Why I needed both records

The SSH daemon records whether the supplied authentication succeeded. The session accounting file records login sessions and terminal assignments. I aligned the records by account, source and time because more than one authentication could belong to the same account.

The first success still matters. It establishes the earliest known working credential in this sequence. The later pair gives the stronger timestamp for interactive use. I kept both times in the chronology because they answer different questions.

[All investigations](../README.md)
