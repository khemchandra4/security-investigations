# Connected | Following a request through a phone system

I initially saw SSH, HTTP and HTTPS. The web inventory included Apache and PHP, but the first useful clue was the branding on the landing page.

![Four FreePBX entry points](images/connected-interface.png)

## Four buttons, several identities

I compared the administration prompt with the support sign-in screen. The first appeared over the FreePBX landing page. The second identified Sangoma's customer portal. The landing page linked to both, even though they had separate authentication contexts.

| Browser observation | What the identity belongs to |
| --- | --- |
| FreePBX Administration | The local PBX management application |
| User Control Panel | A user of the phone system |
| Operator Panel | The operator interface |
| Get Support | The vendor's customer portal |

The browser can carry several cookies at once, with each cookie scoped by domain and path. A successful support session would tell me very little about access to the local PBX.

## Where FreePBX ends and Asterisk begins

The terminal prompt showed `asterisk@connected`. I checked the local account record to see what that name meant on the host.

```text
asterisk:x:999:1000::/home/asterisk:/bin/bash
```

The account had UID `999` and primary GID `1000`. I found the same name in the FreePBX database configuration, where `AMPDBNAME` was `asterisk` and `AMPDBUSER` was `freepbxuser`. That distinction matters when reading a database log. The word `asterisk` could identify the database even when the connection used a different account.

## A second HTTP response

From the host I recorded a response from a local listener on port 4000. I had already seen Apache on the web interface. Here the headers and body pointed to another component.

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json; charset=utf-8
Server: Python/3.6 aiohttp/2.2.4

{"status": 400, "message": "Vega to proxy to isn't specified"}
```

The message gave me a reason to look for Vega in the installed Python packages. I found `aiovega` modules on the host. The response established that the listener handled a request and rejected it over a missing destination. I had no trace connecting it to a particular click on the FreePBX page.

## Following a service restart

The host inventory also included `incrontab`. My notes associated a DAHDI restart with `IN_CLOSE_WRITE`, a filesystem event generated when a file opened for writing is closed. That changed where I would look for a record of a restart. A scheduled job history could miss an action initiated by a file event.

The notes describe a privileged restart job. To confirm that it ran, I would want the active watch rule and a process record showing the job's effective UID. To attribute the initiating write to a person, I would also need a file audit event and a matching application session. The account entry and the browser screenshots leave that attribution open.

[All investigations](../README.md)
