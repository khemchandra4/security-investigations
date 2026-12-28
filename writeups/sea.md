# Sea | What the HTTP response told me about the session

The Linux host exposed SSH and HTTP. The page title gave me a site name, but the most interesting part of my initial output was a small block about cookies.

```text
http-server-header: Apache/2.4.41 (Ubuntu)
http-title: Sea - Home
http-cookie-flags:
    PHPSESSID:
        httponly flag not set
```

## Separating the web server from the application

I could identify Apache from the header and a PHP session from the cookie name. Neither identified the CMS. Sea runs WonderCMS at the application layer. The lines above identify the surrounding Apache and PHP stack. They contain no CMS fingerprint. Keeping those layers separate matters because patching the web server alone leaves application code untouched.

## What the missing flag changes

I broke the cookie behaviour into two paths. The browser can attach a matching cookie to an HTTP request automatically. JavaScript running in the origin can also read cookies that are visible to the document. `HttpOnly` restricts the second path.

| Attribute | Browser behaviour it affects |
| --- | --- |
| HttpOnly | Whether the cookie is visible to document scripts |
| Secure | Whether the browser restricts transmission to secure connections |
| SameSite | When the browser sends a cookie with cross-site requests |

My result concerned the first row. It tells me nothing about the other two. Even with HttpOnly enabled, a browser can still attach a session cookie to a request initiated by a page. This helped me understand why protecting the cookie value and controlling what a signed-in browser can do are different security problems.

[All investigations](../README.md)
