# Sea | What the initial web inventory established

I recorded SSH and HTTP on the Linux host. The HTTP output included an Apache/2.4.41 banner and a cookie-flags check. The version in that output identifies the web server.

The cookie check is a separate observation. The scan reported that `PHPSESSID` lacked the `HttpOnly` flag. That finding alone does not show that a session was stolen or that an attacker could execute script.

[All investigations](../README.md)
