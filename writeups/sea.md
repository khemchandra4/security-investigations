# Sea | From a Bike theme to the privileged log viewer

**Red Team | HTB Machine | Linux**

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

## What the administrator's browser could do

The site accepted website suggestions through a contact form. That gave an administrator a reason to open a visitor-supplied link. The relevant flaw in WonderCMS was cross-site scripting. A script running in the CMS origin could issue requests with the administrator's existing session.

I had initially focused on `HttpOnly`. It controls whether a script can read the cookie value. The browser can still attach the cookie to a same-origin request even when the script never sees its contents. That distinction explains why changing the flag alone leaves the important part of this attack intact.

The administrator could install extensions. The browser authorized the installation, while PHP on the server executed the installed code. The resulting Linux identity was the web worker, `www-data`. The CMS administrator and the web worker held privileges in two different systems.

## From the web worker to a local account

WonderCMS uses files for persistent storage. That put the application's account data inside the web worker's read permissions. The stored password verifier was relevant because the underlying password was also valid for the local account `amay`. The change to a Linux user opened up an internal monitoring application that the public homepage never exposed.

## Root in the monitoring application

The monitoring page offered log analysis. It handed the selected filename to a shell running with elevated privileges. A filename should select the data for the analysis. Here it could also change the operation being performed. The monitor was already running as root, so the extra work inherited that identity.

Sea had two separate interpretation failures. The administrator's browser treated input as script under the CMS origin. Later the monitor treated input as part of a privileged command. The first gave access as the web worker, password reuse connected that account to `amay`, and the second ended in root access.

[Red Team](../README.md#red-team)
