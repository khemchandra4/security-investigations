# Vaccine | Following a login from a backup into PHP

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

## Why a source backup mattered

A normal browser receives the rendered response. The backup preserved the comparison logic itself. That put authentication details outside the boundary where PHP would ordinarily execute them.

After login the application exposed a search form. That was a new trust boundary. A SQL injection flaw in the search path allowed the input to alter the query. The database service processed the query, and the resulting host session ran as `postgres`. The change in identity made sense once I drew the flow as browser to PHP to PostgreSQL. I had started with a web login, yet the process doing the database work had a separate Linux identity.

## The editor was part of the permission

I checked which administrative operations were delegated to that service account. The rule I recorded involved `vi` and a PostgreSQL 11 configuration file. I initially focused on the filename. The more important detail was the program allowed to edit it. A general-purpose editor has capabilities beyond changing one document, so permission to run it with elevated privileges can be much broader than permission to change a single setting.

[All investigations](../README.md)
