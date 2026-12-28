# Sea | Service fingerprinting and session-cookie review

**Red Team | HTB Machine | Linux**

I found SSH and HTTP open on Sea. The HTTP probe flagged a missing `HttpOnly` attribute on the site's PHP session cookie.

```text
http-server-header: Apache/2.4.41 (Ubuntu)
http-title: Sea - Home
http-cookie-flags:
    PHPSESSID:
        httponly flag not set
```

## Services on ports 22 and 80

Of the 1,000 TCP ports I checked, 998 returned resets. The HTTP service line and the `Server` header came from the same probe.

| Observation | Component identified | Version recorded |
| --- | --- | --- |
| Port 22 service probe | OpenSSH | 8.2p1 Ubuntu 4ubuntu0.11 |
| Port 80 HTTP header | Apache httpd | 2.4.41 (Ubuntu) |
| Page title | Web application | `Sea - Home` (CMS not identified in saved scan) |
| `PHPSESSID` cookie flags | PHP session cookie | `HttpOnly` not set |

## Session cookie exposure

The missing `HttpOnly` attribute left the cookie readable by scripts on that page. The scan established the cookie setting. It gave me no evidence of script injection or session theft.

Setting `HttpOnly` would block that direct read. The browser could still attach the cookie to same-origin requests made by a script.

[Red Team](../README.md#red-team)
