# Connected | From FreePBX to the Asterisk service account

**Red Team | HTB Machine**

My scan showed SSH and an Apache web server on HTTP and HTTPS. The landing page gave me four entry points into the phone system and its support services.

![FreePBX landing page with administration, user, operator and support links](images/connected-interface.png)

I opened the administration and support links. FreePBX presented its own login prompt. The support link took me to Sangoma's customer portal. I continued with the local administration interface.

## A timeout during login

My first FreePBX test reported an administrator row inserted into `ampusers`. The next request timed out during login. I had a message about a database change and no confirmation of an authenticated browser session.

Running a second PoC for the same FreePBX issue (`CVE-2025-57819`) gave me a shell with the prompt `asterisk@connected`. I checked the local account record and found UID 999, primary GID 1000 and a home directory at `/home/asterisk`. The sudo listing was blocked.

I found the same name in the FreePBX configuration. Here it identified the database. The application used `freepbxuser` to connect to that database on localhost. The shell prompt and the database settings described two different accounts.

## A second web service

From the Asterisk session I reached a local listener on port 4000. It returned HTTP 400 with a JSON message saying that the Vega destination was missing. The server header identified Python 3.6 and aiohttp 2.2.4. I found the corresponding `aiovega` modules on disk.

That response established that the local listener was reachable from my shell. The request ended at the missing destination check.

## The DAHDI restart

I found `incrontab` among the installed utilities. My notes describe a DAHDI restart tied to `IN_CLOSE_WRITE`, the event generated when a file opened for writing closes. They identify a root-run restart job and a configuration file writable by `asterisk`.

There are two distinct permissions here. Asterisk could change the file. The restart job had authority to interpret it as root. Installing `incrontab` establishes neither that a watch was active nor that a particular write triggered a restart.

The account record settled the result of the second FreePBX PoC: an interactive **Asterisk service shell with UID 999**. The DAHDI configuration noted a potential privileged-restart path, though without an active `incrontab` listing the only identity verified here belongs to the phone service.

[Red Team](../README.md#red-team)
