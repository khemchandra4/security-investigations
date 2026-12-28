# Vaccine | From an FTP backup to a privileged PostgreSQL editor

**Red Team | HTB Starting Point | Linux**

I found a file named `backup.zip` while working through the FTP portion of Vaccine. The files I kept included `index.php` and `style.css`. The stylesheet explained how the page looked. The PHP file showed me what actually happened when someone submitted the form.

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

The request includes a Cookie header. The parameter tells me which input the dashboard accepted. Its presence alone does not establish whether any database query ran successfully.

I also checked what followed the redirect in `index.php`. The file has no explicit `exit` or `die` after the header call. Sending a Location header tells the browser where to go next. PHP can continue processing the rest of that request. This matters when reading a login handler because the destination visible in the browser can hide the rest of the server-side control flow.

## Why a source backup mattered

A normal browser receives the rendered response. The backup preserved the comparison logic itself. That put authentication details outside the boundary where PHP would ordinarily execute them.

After login the application exposed a search form. That was a new trust boundary. A SQL injection flaw in the search path allowed the input to alter the query. The database service processed the query, and the resulting host session ran as `postgres`. The change in identity made sense once I drew the flow as browser to PHP to PostgreSQL. I had started with a web login, yet the process doing the database work had a separate Linux identity.

## The editor was part of the permission

I checked which administrative operations were delegated to that service account. The rule I recorded involved `vi` and a PostgreSQL 11 configuration file. I initially focused on the filename. The more important detail was the program allowed to edit it. A general-purpose editor has capabilities beyond changing one document, so permission to run it with elevated privileges can be much broader than permission to change a single setting.

## Which account actually had root privileges?

| Event | Identity or authority established |
| --- | --- |
| PHP wrote the session and returned a redirect | An authenticated website session |
| The dashboard search reached PostgreSQL | A host shell under the database service account |
| The delegated editor opened the configuration | A process running as root |

The last row explains why the configuration contents were incidental. The operating system checked the delegated command when it launched the editor. It did not restrict the editor's remaining work to those configuration bytes. My database shell was still `postgres`, but the editor it started had root privileges. That was the decisive escalation on Vaccine.

[Red Team](../README.md#red-team)
