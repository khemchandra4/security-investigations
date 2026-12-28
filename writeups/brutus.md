# Brutus | From accepted SSH password to interactive session

**Blue Team | HTB Sherlock | Guided review**

I compared the Cyberjunkie and Sebh24 walkthrough with 0xdf's timeline. The first SSH authentication succeeded **65 seconds** before `wtmp` recorded an interactive terminal.

## Reconstructing the session

| Time (UTC) | Artifact | Event | What it establishes |
| --- | --- | --- | --- |
| 06:31:40 | `auth.log` | First successful password authentication | The account accepted the credential. |
| 06:32:44 | `auth.log` | Successful authentication as `root` | A later accepted login, one second before the interactive record. |
| 06:32:45 | `wtmp` | Interactive terminal session opened | The best-supported start time for hands-on terminal activity. |
| 06:37:24 | `auth.log` | Session 37 closed | A corroborating end marker for the session. |

The host used UTC, so I could compare the timestamps directly.

## How long was the terminal open?

I measured **4 minutes 39 seconds** from the terminal assignment at 06:32:45 UTC to the close of session 37 at 06:37:24. Starting at the first accepted password would give 5 minutes 44 seconds and include 65 seconds before the recorded terminal session.

## Following the activity after login

The new local account added to the sudo group gave the operator another privileged identity. The later `sudo` record shows a download request. It contains no result from the remote server or execution record for the file.

[Blue Team](../README.md#blue-team)
