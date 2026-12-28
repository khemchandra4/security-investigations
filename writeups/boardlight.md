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
| Two malformed host values | 400 | 301 B each | 26 each | 11 each |

All three results differed from the baseline. Two returned HTTP 400 with identical size, word and line counts. I grouped those as likely variants of the same error response. The third was **9,589 bytes smaller** than the original page and had a substantial body of its own.

That was my first useful distinction between a path and a virtual host. The browser can talk to the same address and port while the HTTP host name determines which application answers. Opening the CRM in Firefox confirmed it.

![The CRM login page identifying Dolibarr 17.0.0](images/boardlight-login.png)

## The login that looked like a failure

The login page gave me a product and a version, **Dolibarr 17.0.0**. The application still accepted its default administrator login. The first page after authentication looked like a failure.

![Dolibarr shows an access denial while the current login is visible](images/boardlight-session.png)

The red banner caught my attention first. Then I noticed the current login underneath it, the account in the top right, and the Websites menu. The session had an identity. The message listed multiple reasons why the requested page might be unavailable, including a disabled module or insufficient permissions. I couldn't tell which one applied from the banner alone.

## From Dolibarr to the web service account

The issue I recorded for this version was **CVE-2023-30253**, an authenticated code execution flaw in the website editor. The important boundary was between content a CRM user could edit and code the server could execute. The editor's validation and PHP's interpretation of the saved content disagreed.

The result in my terminal made that distinction concrete. My shell was running as `www-data`, with a working directory under the CRM's `htdocs/public/website` tree. The process inherited the web service's Linux permissions. The name displayed in the CRM had no bearing on that UID.

## Why the configuration mattered

I followed the application directory back to its configuration. This is the listing I kept.

![The live configuration beside an example and an older copy](images/boardlight-config-list.png)

| File | What it told me |
| --- | --- |
| `conf.php` | The application had a live configuration. |
| `conf.php.example` | I had a template to compare against the populated settings. |
| `conf.php.old` | An earlier copy survived alongside the current one. |

The database connection settings contained a credential. Finding it answered how the application authenticated to its database. A separate observation tied it to the operating system. I had identified a local account, `larissa`, and my SSH session as that user succeeded with the same secret. I recovered the user flag in that session.

That was the point where the scope changed. A database credential had also been accepted by a different authentication service. Rotating only the database password would have left the second use untouched.

## From the local account to root

With a regular user session established, I wanted to know which programs could run with a different effective identity. I reviewed the files with the set-user-ID bit set. The entries that stood out belonged to **Enlightenment**, a desktop environment on a machine I had encountered through web and SSH services.

A setuid executable can run with the effective UID of its owner. For a root-owned helper that means a standard user can request a privileged operation. The security question is how narrowly the helper constrains that operation.

The relevant flaw was **CVE-2022-37706** in `enlightenment_sys`. The helper handled a filesystem path unsafely when passing work to a shell. That put shell interpretation inside a privileged operation. I reached a root shell and recovered the root flag.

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

The dotted line represents a shared secret. A process running as `www-data` and an SSH session for `larissa` have different login contexts. Credential reuse explains the link between them. It would be misleading to draw the SSH login as a child process of the web server.

## What changed at each step

| Where I was | What established it |
| --- | --- |
| Dolibarr session | A named login remained visible on the denied page. |
| Web process | The shell ran as `www-data` in the website tree. |
| Local account | SSH accepted the reused credential for `larissa`. |
| Root | The privileged helper ran with elevated authority and the final shell had root access. |

The most misleading screen in the whole box was the access denial. Reading the rest of that page kept me from discarding a working login. The three Linux identities told the rest of the story. The web process was `www-data`, the SSH user was `larissa`, and the final shell ran as root.

[Red Team](../README.md#red-team)
