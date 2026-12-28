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

On submission, line 6 records the login in the session before line 7 redirects the browser. I could see that sequence because the backup contained the PHP source.

## Connecting the redirect to the next request

Line 5 compares an `md5` hash of the submitted password in PHP. I matched the redirect destination on line 7 to a dashboard request in my browser traffic.

```http
GET /dashboard.php?search=[value omitted] HTTP/1.1
```

The request includes a `Cookie` header and a `search` parameter accepted by the dashboard. In my saved lab log, passing that request to `sqlmap` confirmed PostgreSQL SQL injection and produced an OS shell (`--os-shell`) running as `postgres`, where I read `user.txt`.

I also checked what followed the redirect in `index.php`. There is no explicit `exit` or `die` after `header("Location: ...")`, so PHP can keep executing the rest of the script after sending the redirect header.

## The editor was part of the permission

The `postgres` account could open the PostgreSQL 11 configuration file in a privileged editor. My first attempt used different arguments and the policy rejected it. The rule limited which file the editor opened, but the editor itself still ran as root.

## Which account actually had root privileges?

| Event | Identity or authority established |
| --- | --- |
| PHP wrote the session and returned a redirect | An authenticated website session |
| The dashboard search reached PostgreSQL | A host shell under the database service account |
| The delegated editor opened the configuration | A process running as root |

The editor opened a shell with root privileges. My original database session still ran as `postgres`.

[Red Team](../README.md#red-team)
