# Brutus | From accepted SSH password to interactive session

Guided Sherlock retrospective, based on the Cyberjunkie and Sebh24 walkthrough and 0xdf's timeline. The key distinction is between an authentication being accepted and a terminal being assigned to the account.

## Reconstructing the session

| Time (UTC) | Artifact | Event | What it establishes |
| --- | --- | --- | --- |
| 06:31:40 | `auth.log` | First successful password authentication | The account accepted the credential. |
| 06:32:44 | `auth.log` | Successful authentication as `root` | A later accepted login, one second before the interactive record. |
| 06:32:45 | `wtmp` | Interactive terminal session opened | The best-supported start time for hands-on terminal activity. |
| 06:37:24 | `auth.log` | Session 37 closed | A corroborating end marker for the session. |

The first success and terminal start are **65 seconds apart**. The later authentication is **one second** before the `wtmp` entry. This is why I preserve both authentication rows instead of treating the earliest accepted password as proof that an interactive shell had already begun. The host's system timezone was UTC, so the `wtmp` time needs no local-time conversion.

## How long was the terminal open?

Using the first password acceptance as the start gives 5 minutes 44 seconds until session 37 closed. Using the terminal timestamp gives **4 minutes 39 seconds**. The extra 65 seconds came entirely from choosing the earlier event. For a timeline of interactive activity I used the shorter interval.

## Following the activity after login

After login, a new local account was added to the sudo group, a persistence and privilege change distinct from the earlier `root` authentication. A later `sudo` entry records a command requesting a script download. The log establishes which command was requested. It leaves the download result and execution status open.

`auth.log` records SSH authentication and authenticated `sudo` activity, while `wtmp` records terminal/session assignment and closure.

[All investigations](../README.md)
