# CozyHosting | Why 68 successful requests became seven nonempty responses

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

## Reproducing the count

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

## Identifying the application behind nginx

The 634-byte response was the Spring Boot Actuator index. Its linked resources explained the seemingly unrelated JSON responses. Health described service status, mappings described how the application routed requests, and beans described objects managed by Spring. The server banner had only identified the web server facing my browser.

## A session is already authenticated state

The 95-byte session response was the link between the management interface and the dashboard. The session cookie opened the dashboard in my browser. A login form asks for proof of identity. On subsequent requests the application recognises a session identifier and retrieves the identity associated with it. That makes the identifier itself sensitive for as long as the session remains valid.

This is why I kept the byte counts. Discarding the smallest responses would have removed the health and session observations together. Grouping only the empty responses kept both in view.

[All investigations](../README.md)
