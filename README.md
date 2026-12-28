# Security investigations

**[Red Team](#red-team)** | **[Blue Team](#blue-team)** | **[Linux foundations](#linux-foundations)**

Packet captures, log investigations, Active Directory membership checks, and AWS detection exercises using sanitized evidence extracts and zero-dependency Python/SQL replays (`detections/replay.py`, `detections/console-login/replay.py`).

On Cap, an FTP download failed. The password had already crossed the wire. The [machine walkthrough](writeups/cap.md) follows that password into an SSH session and ends at root. The [packet analysis](cases/cap.md) reconstructs the conversation frame by frame and shows exactly what the client retrieved.

## Red Team

### Hack The Box machines

| Machine | How access changed |
| --- | --- |
| [BoardLight](writeups/boardlight.md) | A Dolibarr page said access denied while I was signed in. The session led to a web shell, a local user and root. |
| [Cap](writeups/cap.md) | A network snapshot exposed a reused password. Python's file capabilities explained the change to UID 0. |
| [CozyHosting](writeups/cozyhost.md) | Directory enumeration exposed Spring Boot Actuator endpoints; a 95-byte `/actuator/sessions` response returned `kanderson` session identifiers (post-session steps not preserved locally). |
| [DevArea](writeups/devarea.md) | I matched a SOAP report to four Java classes, identified Hoverfly's service account and verified root in a separate shell. |
| [Facts](writeups/facts.md) | The CMS pointed to MinIO. An internal bucket exposed a user's key and Facter ran with root privileges. |
| [Sea](writeups/sea.md) (Recon only) | Saved evidence covers Nmap reconnaissance (OpenSSH 8.2p1, Apache 2.4.41, `PHPSESSID` missing `HttpOnly`); post-scan steps are not preserved locally. |
| [Connected](writeups/connected.md) | After an `ampusers` login timeout, a separate FreePBX PoC produced a shell under Asterisk (UID 999). |
| [DevHub](writeups/devhub.md) | Two Linux accounts saw different sides of a root-owned MCP operations service whose dispatcher exposed hidden handlers. |
| [Kobold](writeups/kobold.md) | A separate process reached Docker and read a protected host file while the original shell remained unprivileged. |
| [Logging](writeups/logging-ad.md) | Nested AD group deduplication on the built-in Denied RODC Password Replication Group reduced eight direct entries to three distinct users. |
| [Vaccine](writeups/vaccine.md) (Starting Point) | Anonymous FTP exposed `backup.zip` and `index.php`; PostgreSQL SQL injection gave a `postgres` shell, and `sudo /bin/vi` enabled root escalation. |

## Blue Team

### Packet and host investigations

| Case | Finding |
| --- | --- |
| [Vantage](writeups/vantage.md) | Two authenticated Swift requests returned 28 and 50 rows. A split response needed reassembly. |
| [Cap](cases/cap.md) | FTP authentication and two directory listings succeeded. The server rejected the file request. |
| [Logging](writeups/logging.md) | IdentitySync spent 58 seconds stopped. Six duplicate scheduling messages described one planned time. |
| [Noted](writeups/noted.md) | A signed low word in editor history dated a Java file modification to 09:53:23 UTC. |

### Cloud monitoring

| Case | Finding |
| --- | --- |
| [AWS console sign-ins](cases/aws-console.md) | A disputed success nine seconds into the next period changed the alert decision. [Replay both scenarios](detections/console-login/README.md). |
| [VPC Flow Logs](cases/vpc-scan.md) | Athena counted 204 rejected records across 100 ports for one source and destination. |

### Guided Sherlock reviews

| Case | Finding |
| --- | --- |
| [Brutus](writeups/brutus.md) | The interactive session began 65 seconds after the first accepted password and lasted 4 minutes 39 seconds. |
| [MangoBleed](writeups/mangobleed.md) | The operator staged a database directory for collection after gaining interactive access. |
| [Meerkat](writeups/meerkat.md) | The successful Bonita login broke a run of HTTP 401 responses. NetworkMiner's 72 entries included duplicates. |

## Linux foundations

[OverTheWire Bandit](writeups/bandit.md) covers file signatures, nested compression and the duplicate lines that slipped past `uniq`.
