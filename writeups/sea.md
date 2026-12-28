# Sea | What the HTTP response told me about the session

The Linux host exposed SSH and HTTP. The page title gave me a site name, but the most interesting part of my initial output was a small block about cookies.

```text
http-server-header: Apache/2.4.41 (Ubuntu)
http-title: Sea - Home
http-cookie-flags:
    PHPSESSID:
        httponly flag not set
```

## Checking the scope of the first result

The saved service listing covered 1,000 TCP ports. It recorded 998 closed with resets and two open. SSH reported OpenSSH 8.2p1 with Ubuntu packaging. HTTP reported Apache 2.4.41. I kept the scope at those 1,000 entries because the arithmetic accounts for every result in that sample.

The server header and the HTTP service line both named Apache. They can come from the same response, so counting them twice as independent evidence would overstate my confidence. The session cookie added a different observation about the application behind the server.

## Separating the web server from the application

I could identify Apache from the header and a PHP session from the cookie name. Neither identified the CMS. The missing link was the Bike theme. Its README identifies the theme as a WonderCMS theme. The version string `3.2.0` belongs to that theme. Assigning the same number to WonderCMS would mix up two independently versioned components.

| Evidence | Component identified | Version available |
| --- | --- | --- |
| HTTP server header | Apache | 2.4.41 |
| Session cookie name | PHP session handling | Unknown |
| Bike theme metadata | Theme | 3.2.0 |
| Theme README | WonderCMS ecosystem | CMS version unknown |

That distinction changed how I read the cookie finding. It applied to a session on this site. I couldn't use the Apache version or the theme release to tell which version of PHP created that session.

## What the missing flag changes

I broke the cookie behaviour into two paths. The browser can attach a matching cookie to an HTTP request automatically. JavaScript running in the origin can also read cookies that are visible to the document. `HttpOnly` restricts the second path.

| Attribute | Browser behaviour it affects |
| --- | --- |
| HttpOnly | Whether the cookie is visible to document scripts |
| Secure | Whether the browser restricts transmission to secure connections |
| SameSite | When the browser sends a cookie with cross-site requests |

My result concerned the first row. It tells me nothing about the other two. Even with HttpOnly enabled, a browser can still attach a session cookie to a request initiated by a page. This helped me understand why protecting the cookie value and controlling what a signed-in browser can do are different security problems.

[All investigations](../README.md)
