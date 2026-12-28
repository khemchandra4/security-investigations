# BoardLight | From a denied Dolibarr page to root

**Red Team | HTB Machine | Linux | Easy**

My first look at BoardLight turned up a company website with an About page and a contact form. By the end I had been through a CRM session, a web service account, a local user and root. The part that tripped me up was the CRM telling me **Access denied** while I was already signed in.

## Two sites on one address

My initial inventory showed SSH on TCP 22 and Apache on TCP 80. I opened the web page in Firefox and used dirsearch to compare what the server returned for different paths. I kept finding pieces of the same site. The company pages and static assets explained the navigation, but I still hadn't seen anything that looked like a business application.

I went back to the HTTP responses. One detail in my ffuf output made the CRM stand out.

| Response in my capture | HTTP status | Body size | Words | Lines |
| --- | ---: | ---: | ---: | ---: |
| Repeated page size used as the baseline | n/a | 15,949 B | n/a | n/a |
| CRM | 200 | 6,360 B | 397 | 150 |
| Two `#`-prefixed wordlist lines | 400 | 301 B each | 26 each | 11 each |

All three results differed from the baseline. Two returned HTTP 400 with identical size, word and line counts. I grouped those as likely variants of the same error response. The third was **9,589 bytes smaller** than the original page and had a substantial body of its own.

That was my first useful distinction between a path and a virtual host. The browser can talk to the same address and port while the HTTP host name determines which application answers. Opening the CRM in Firefox confirmed it.

![The CRM login page identifying Dolibarr 17.0.0](images/boardlight-login.png)

## The login that looked like a failure

The login page gave me a product and a version, **Dolibarr 17.0.0**. The application still accepted its default administrator login. The first page after authentication looked like a failure.

![Dolibarr shows an access denial while the current login is visible](images/boardlight-session.png)

The red banner caught my attention first. Then I noticed the current login underneath it, the account in the top right, and the active `Websites` menu (while `Setup`, `Admin Tools`, and `Users & Groups` appeared greyed out). The session had an identity; the banner alone did not distinguish a disabled module from insufficient permissions.

## From Dolibarr to the web service account

The issue I recorded for this version was **CVE-2023-30253**, an authenticated code execution flaw in the website editor. The important boundary was between content a CRM user could edit and code the server could execute. The editor's validation and PHP's interpretation of the saved content disagreed.

The result in my terminal made that distinction concrete. My shell was running as `www-data`, with a working directory under the CRM's `htdocs/public/website` tree. The process inherited the web service's Linux permissions. The name displayed in the CRM had no bearing on that UID.

## Why the configuration mattered

I found three configuration files under the application directory.

![The live configuration listed with an example and an older copy](images/boardlight-config-list.png)

| File | What it told me |
| --- | --- |
| `conf.php` | The application had a live configuration. |
| `conf.php.example` | I had a template to compare against the populated settings. |
| `conf.php.old` | An earlier copy survived alongside the current one. |

I found a credential in the database connection settings. SSH accepted the same secret for the local account `larissa`, and I recovered the user flag in that session.

Changing the database password alone would have left `larissa`'s SSH login exposed.

## From the local account to root

With a regular user session established, I checked setuid binaries and found **Enlightenment** helpers on a headless web/SSH host. The relevant flaw was **CVE-2022-37706** in `enlightenment_sys`, which passed a filesystem path unsafely to a shell while running with root privileges. I reached a root shell and recovered the root flag.

## Reconstructing the identities

I drew out the transitions because the same word, *user*, meant something different in every window I had open.

```mermaid
flowchart LR
    A[CRM session] -->|Website execution| B[Web process]
    B -->|Linux identity| C[www-data]
    C -.->|Reused database secret| D[SSH session]
    D -->|Linux identity| E[larissa]
    E -->|Privileged helper| F[root]
```

The dotted line marks credential reuse. I opened a separate SSH session as `larissa` while the web process ran as `www-data`.

[Red Team](../README.md#red-team)
