# Sea | Service fingerprinting and session-cookie review

**Red Team | HTB Machine | Linux**

Initial scanning on Sea showed SSH and HTTP open. Beyond the Apache version and page title, the most actionable web observation was a PHP session cookie lacking the `HttpOnly` flag.

```text
http-server-header: Apache/2.4.41 (Ubuntu)
http-title: Sea - Home
http-cookie-flags:
    PHPSESSID:
        httponly flag not set
```

## Checking the scope of the first result

The saved service listing covered 1,000 TCP ports: 998 closed with resets and two open. SSH reported `OpenSSH 8.2p1` (Ubuntu packaging) and HTTP reported `Apache 2.4.41` (Ubuntu). The `Server` header and the HTTP service line both name Apache because they come from the same HTTP service probe.

| Observation | Component identified | Version recorded |
| --- | --- | --- |
| Port 22 service probe | OpenSSH | 8.2p1 Ubuntu 4ubuntu0.11 |
| Port 80 HTTP header | Apache httpd | 2.4.41 (Ubuntu) |
| Page title | Web application | `Sea - Home` (CMS not identified in saved scan) |
| `PHPSESSID` cookie flags | PHP session cookie | `HttpOnly` not set |

## What the missing flag does and does not prove

A missing `HttpOnly` flag allows client-side JavaScript running in the same origin to read `PHPSESSID` if an XSS flaw exists, and signals weaker default session hardening. It does not by itself prove XSS, identify the underlying CMS, or give access to the server. Conversely, setting `HttpOnly` prevents reading the cookie value via `document.cookie`, but same-origin scripts can still issue authenticated requests that the browser attaches the cookie to automatically.

[Red Team](../README.md#red-team)
