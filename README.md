# Security investigations

Start with **[BoardLight](writeups/boardlight.md)** for a Linux machine walkthrough. I followed a second web application from an unexpected HTTP response to a Dolibarr session and three different Linux identities.

For packet analysis, **[Cap](cases/cap.md)** reconstructs an FTP login frame by frame. **[Vantage](writeups/vantage.md)** takes two captures of the same network and measures how closely their timestamps agree. The paired observations are included as a CSV.

For a hands-on example, [run the flow-log query locally](cases/vpc-scan.md) or [compare two simulated sign-in alerts](detections/console-login/README.md). Both exercises run on synthetic data using Python 3. The sign-in exercise also includes example Splunk searches.

## Cloud monitoring

| Case | Finding |
| --- | --- |
| [AWS console sign-ins](cases/aws-console.md) | Three failures in five minutes can involve three different people. |
| [VPC Flow Logs](cases/vpc-scan.md) | One pair accounted for 204 rejected records across 100 ports. |

## Packet and host investigations

| Case | Finding |
| --- | --- |
| [Cap](cases/cap.md) | Two directory listings succeeded. The file request failed after a successful FTP login. |
| [Vantage](writeups/vantage.md) | I matched Keystone tokens to two Swift downloads, then reassembled a split CSV response. |
| [Logging](writeups/logging.md) | I measured a 58-second restart and found seven entries dated February 29 in a non-leap year. |
| [Noted](writeups/noted.md) | I converted a signed low word and a high word into a Windows FILETIME. |

## Application and service reviews

| Case | Finding |
| --- | --- |
| [Facts](writeups/facts.md) | I matched the CMS endpoint to a MinIO bucket and checked what the storage client actually read. |
| [Connected](writeups/connected.md) | I traced the boundaries between FreePBX, the support portal and Asterisk. |
| [CozyHosting](writeups/cozyhost.md) | 61 of 68 HTTP 200 responses were empty. The 95-byte response explained the session state. |
| [DevArea](writeups/devarea.md) | I traced a SOAP report through four Java classes in a 3,959-entry archive. |
| [DevHub](writeups/devhub.md) | The Inspector showed no servers, while a hardcoded health response suggested the service was available. |
| [Kobold](writeups/kobold.md) | I compared the shell group list with evidence of a later Docker daemon query. |
| [Sea](writeups/sea.md) | I examined what a missing HttpOnly flag changed for a PHP session. |
| [Vaccine](writeups/vaccine.md) | I matched the PHP redirect in a saved backup to the dashboard request in my browser traffic. |
| [BoardLight](writeups/boardlight.md) | Two virtual hosts, a Dolibarr session, credential reuse and a privileged Linux helper. |

## Linux foundations

[OverTheWire Bandit](writeups/bandit.md) covers identifying file types and comparing repeated records.

## Guided case reviews

| Case | Finding |
| --- | --- |
| [Brutus](writeups/brutus.md) | SSH authentication and an interactive terminal session began at different times. |
| [MangoBleed](writeups/mangobleed.md) | A database directory was staged for sharing. Transfer remained unverified. |
| [Meerkat](writeups/meerkat.md) | An HTTP response could help confirm whether a login attempt succeeded. |
