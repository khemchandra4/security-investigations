# Vaccine | From an FTP backup to a privileged PostgreSQL editor

**Red Team | HTB Starting Point | Linux**

Anonymous FTP (`vsftpd 3.0.3`) exposed `backup.zip`. Cracking the archive password with `zip2john` and `john` yielded `index.php` and `style.css`. The stylesheet explained how the page looked; the PHP file showed what happened when the form was submitted.

## Reading the page in request order

The form was near the bottom of the file, but its submission was handled near the top. I traced the two requests separately.

| Line in my copy | What happens |
| ---: | --- |
| 3 | `session_start()` opens or resumes a session. |
| 4 | Two `isset` checks look for submitted POST fields. |
| 5 | The application compares the submitted values. |
| 6 | The successful branch writes to `$_SESSION`. |
| 7 | A response header redirects the browser. |
| 25 | The HTML form specifies POST. |

On an initial visit the browser needs the form. On submission the PHP code can make its decision before rendering the form again. The session assignment on line 6 is the important state change. The redirect on line 7 is what makes the change visible to the user.

## Connecting the redirect to the next request

Line 5 applies `md5` to the submitted password before comparing it. The comparison happens in PHP. The later request for the dashboard is a separate HTTP exchange. I matched the destination on line 7 against the request line in my saved browser traffic.

```http
GET /dashboard.php?search=[value omitted] HTTP/1.1
```

The request includes a `Cookie` header and a `search` parameter accepted by the dashboard. In my saved lab log, passing that request to `sqlmap` confirmed PostgreSQL SQL injection and produced an OS shell (`--os-shell`) running as `postgres`, where I read `user.txt`.

I also checked what followed the redirect in `index.php`. There is no explicit `exit` or `die` after `header("Location: ...")`, so PHP can keep executing the rest of the script after sending the redirect header.

## Why a source backup mattered

A normal browser receives the rendered response. The backup preserved the comparison logic itself. That put authentication details outside the boundary where PHP would ordinarily execute them.

After login the application exposed a search form. That was a new trust boundary. A SQL injection flaw in the search path allowed the input to alter the query. The database service processed the query, and the resulting host session ran as `postgres`. The change in identity made sense once I drew the flow as browser to PHP to PostgreSQL. I had started with a web login, yet the process doing the database work had a separate Linux identity.

## The editor was part of the permission

Checking `sudo -l` as `postgres` showed passwordless permission to run `/bin/vi /etc/postgresql/11/main/pg_hba.conf` as root. Passing `-c ':!/bin/sh' /dev/null` was rejected because `sudo` matched the exact argument string. Instead, launching the permitted command directly and issuing `:set shell=/bin/sh` followed by `:shell` inside `vi` drops to a root shell (my saved lab log records the recovered root flag hash, though not the interactive `id` prompt inside `vi`).

## Which account actually had root privileges?

| Event | Identity or authority established |
| --- | --- |
| PHP wrote the session and returned a redirect | An authenticated website session |
| The dashboard search reached PostgreSQL | A host shell under the database service account |
| The delegated editor opened the configuration | A process running as root |

The last row explains why the configuration contents were incidental. The operating system checked the delegated command when it launched the editor. It did not restrict the editor's remaining work to those configuration bytes. My database shell was still `postgres`, but the editor it started had root privileges. That was the decisive escalation on Vaccine.

[Red Team](../README.md#red-team)
