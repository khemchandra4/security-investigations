# Security investigations

**[Red Team](#red-team)** | **[Blue Team](#blue-team)** | **[Linux foundations](#linux-foundations)**

On Cap, an FTP download failed. The password had already crossed the wire. The [machine walkthrough](writeups/cap.md) follows that password into an SSH session and ends at root. The [packet analysis](cases/cap.md) reconstructs the conversation frame by frame and shows which commands succeeded and which failed.

## Red Team

### Hack The Box machines

| Machine | Finding |
| --- | --- |
| [BoardLight](writeups/boardlight.md) | A Dolibarr page said access denied while I was signed in. The session led to a web shell, a local user and root. |
| [Cap](writeups/cap.md) | A password exposed in an FTP capture also worked for SSH. A Python file capability explained the change to root. |
| [CozyHosting](writeups/cozyhost.md) | Of 68 successful HTTP responses, 61 were empty. A 95-byte response exposed an active dashboard session. |
| [DevArea](writeups/devarea.md) | The SOAP response identified the Hoverfly service account. A writable interpreter undermined the restrictions on Syswatch. |
| [Facts](writeups/facts.md) | The CMS storage settings led to a MinIO bucket containing a private key. I traced the final change to root to Facter. |
| [Sea](writeups/sea.md) | SSH and HTTP were the only open ports in the sample. The PHP session cookie lacked `HttpOnly`. |
| [Connected](writeups/connected.md) | The FreePBX login timed out. I later confirmed a shell as the Asterisk service account, UID 999. |
| [DevHub](writeups/devhub.md) | The operations service could run a handler that its tool list omitted. I confirmed that difference in the source as `analyst`. |
| [Kobold](writeups/kobold.md) | My original shell stayed unprivileged. A separate process reached Docker and read a protected host file. |
| [Logging](writeups/logging-ad.md) | Eight entries in one Active Directory group led to three distinct users. A service trace exposed a credential. |
| [Vaccine](writeups/vaccine.md) (Starting Point) | The backup contained the PHP login code. The dashboard led to a PostgreSQL shell and an editor running as root. |

## Blue Team

### Packet and host investigations

| Case | Finding |
| --- | --- |
| [Vantage](writeups/vantage.md) | Two authenticated Swift requests returned 28 and 50 rows. A split response needed reassembly. |
| [Cap](cases/cap.md) | FTP authentication and two directory listings succeeded. The server rejected the file request. |
| [Logging](writeups/logging.md) | IdentitySync returned to RUNNING 58 seconds after entering STOPPED. Six identical scheduling messages described one planned time. |
| [Noted](writeups/noted.md) | A signed low word in editor history dated a Java file modification to 09:53:23 UTC. |

### Cloud monitoring

Both exercises include a local replay using Python and synthetic events. The [flow-log replay](detections/replay.py) runs the port-count query in SQLite.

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

[OverTheWire Bandit](writeups/bandit.md) covers levels 0–19: file signatures, nested `xxd`/compression layers, SSH keys, TLS listeners, and setuid helpers.
