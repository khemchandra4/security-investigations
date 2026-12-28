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

The shell I recorded during the PBX portion of the lab ran under the Asterisk service account. That gave me a second kind of identity to compare with the web login. FreePBX provided the management interface. Asterisk was the telephony service underneath it. That distinction explained why a browser identity and a Linux process owner could have entirely different names.

A third component in the notes was `incron`. Ordinary cron schedules actions by time. Incron reacts to filesystem events. This explained why a filesystem event could start a job even when there was no corresponding scheduled time. The HTTP request, the configuration write and a later service action can each belong to a different process.

The strongest evidence I retained here is the separation between the two browser sign-ins. I could identify the components behind the interface, but the screenshots alone cannot tie a particular phone-system change to a particular user.

[All investigations](../README.md)
