# CozyHosting | How a 95-byte response opened the admin dashboard

**Red Team | HTB Machine | Linux**

The nginx homepage looked like a normal hosting site. The confusing part was my directory output. It reported success for dozens of requests in the same second, even though I couldn't see corresponding pages in the browser.

## Counting bodies instead of status codes

I went back to the output and grouped the HTTP 200 entries by the size printed beside them. The [68 response measurements](../evidence/cozy-responses.csv) preserve the time, status and displayed size for each entry.

| Body size | Responses | Content |
| ---: | ---: | --- |
| 0 B | 61 | Empty |
| 15 B | 1 | Health status |
| 95 B | 1 | Session information |
| 634 B | 1 | Management index |
| 4 KB | 1 | Login page |
| 5 KB | 1 | Environment |
| 10 KB | 1 | Request mappings |
| 124 KB | 1 | Application components |

**61 of 68** successes, just under 90%, had no body. The remaining responses also challenged my assumption that larger meant more interesting. The component list was by far the largest. The 95-byte response told me more about authentication.

## Identifying the application behind nginx

The 634-byte response was the Spring Boot Actuator index. Its linked resources explained the seemingly unrelated JSON responses. Health described service status, mappings described how the application routed requests, and beans described objects managed by Spring. The server banner had only identified the web server facing my browser.

## A session is already authenticated state

The 95-byte session response was the link between the management interface and the dashboard. The session cookie opened the dashboard in my browser. A login form asks for proof of identity. On subsequent requests the application recognises a session identifier and retrieves the identity associated with it. That makes the identifier itself sensitive for as long as the session remains valid.

## What ran behind the dashboard

The dashboard offered to configure an SSH connection. That explains the jump from a browser to a Linux process on CozyHosting. The Java application built a system command from the submitted connection details. The shell interpreted part of the input as instructions, giving the application account `app` command execution on the server.

There were two independent identity checks after that. The Spring application used a database login stored in its packaged configuration. PostgreSQL held a separate set of accounts for the hosting site. The password shared between the site's administrator and the local user `josh` came from that second set. Confusing the database login with the website login skips the reason the local account became accessible.

## Why SSH appears twice

| Stage | Who started the SSH client | Effect |
| --- | --- | --- |
| Dashboard | The Java service | Command execution inherited the application account. |
| Local delegation | The system allowed `josh` to run the client as root. | Local work performed by that client inherited elevated privileges. |

The last privilege change happened on CozyHosting itself. The SSH client could start a local helper as root before any remote login finished. The first SSH feature exposed the application account. The second gave the local user root authority.

<details>
<summary>Check the seven nonempty responses against the CSV</summary>

From the repository root I grouped the exported measurements by the exact size label. Keeping the scanner's KB labels avoids inventing byte precision for the larger responses.

```python
import csv
from collections import Counter

with open("evidence/cozy-responses.csv") as stream:
    rows = list(csv.DictReader(stream))
sizes = Counter(row["body_size"] for row in rows)
print(len(rows), sizes["0B"], len(rows) - sizes["0B"])
for row in rows:
    if row["body_size"] != "0B":
        print(row["time"], row["body_size"])
```

```text
68 61 7
08:51:04 634B
08:51:04 5KB
08:51:04 15B
08:51:04 10KB
08:51:05 124KB
08:51:05 95B
08:51:34 4KB
```

The first six nonempty responses were all management resources. The login page appeared 29 seconds after the sessions entry in this output. These are discovery timestamps. They don't measure how long a user took to sign in.

</details>

[Red Team](../README.md#red-team)
