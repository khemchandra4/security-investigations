# Connected | From FreePBX to the Asterisk service account

**Red Team | HTB Machine**

My scan showed SSH and an Apache web server on HTTP and HTTPS. The landing page gave me four entry points into the phone system and its support services.

![FreePBX landing page with administration, user, operator and support links](images/connected-interface.png)

I opened the administration and support links. FreePBX presented its own login prompt. The support link took me to Sangoma's customer portal. I continued with the local administration interface.

## A timeout during login

My first FreePBX test (`CVE-2025-57819` + `CVE-2025-61678`) reported a stacked SQLi admin row inserted into `ampusers`, then timed out during the login request. I had a message about a database change and no confirmation of an authenticated browser session.

Running a second PoC for `CVE-2025-57819` gave me a shell with the prompt `asterisk@connected`. I checked the local account record and found UID 999, primary GID 1000 and a home directory at `/home/asterisk`. The sudo listing was blocked.

I found the same name in the FreePBX configuration, where it identified the database; the application used `freepbxuser` to connect on localhost. The shell prompt and the database settings described two different accounts.

## A second web service

From the Asterisk session I reached a local listener on port 4000. It returned HTTP 400 with a JSON message saying that the Vega destination was missing. The server header identified Python 3.6 and aiohttp 2.2.4, matching `aiovega` modules on disk — including a header-driven handler expecting `X-Vega-Connection`.

That response confirmed the local listener was reachable from my shell; the request ended at the missing destination check.

## The DAHDI restart

I found `incrontab` among the installed utilities. My notes document the escalation hypothesis: writing to `/etc/dahdi/init.conf` (writable by `asterisk`), touching `/var/spool/asterisk/sysadmin/dahdi_restart` to trigger an `IN_CLOSE_WRITE` watch, and relying on `sysadmin_dahdi_restart` running `/etc/init.d/dahdi restart` as root.

Because `incrontab` being installed does not prove an active watch existed — and no `incrontab -l` or `ls -l` output was saved — the only identity verified here remains the **Asterisk service shell (UID 999)**.

[Red Team](../README.md#red-team)
