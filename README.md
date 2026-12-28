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
| [Cap](cases/cap.md) | An FTP success reply confirmed that a readable password worked at capture time. |
| [Vantage](writeups/vantage.md) | 48 shared TCP signatures linked two OpenStack captures. |
| [Logging](writeups/logging.md) | I measured a 58-second restart interval and found seven impossible dates in a second log. |
| [Noted](writeups/noted.md) | I converted a signed low word and a high word into a Windows FILETIME. |

## Application and service reviews

| Case | Finding |
| --- | --- |
| [Facts](writeups/facts.md) | A failed request identified MinIO behind an S3-compatible interface. |
| [Connected](writeups/connected.md) | I traced the boundaries between FreePBX, the support portal and Asterisk. |
| [CozyHosting](writeups/cozyhost.md) | 61 of 68 HTTP 200 responses were empty. The 95-byte response explained the session state. |
| [DevArea](writeups/devarea.md) | I narrowed 3,959 JAR entries to four application classes and compared them with a SOAP request. |
| [DevHub](writeups/devhub.md) | The Inspector, Flask handlers and Jupyter kernel each showed a different part of execution. |
| [Kobold](writeups/kobold.md) | A second inventory identified two missed services. |
| [Sea](writeups/sea.md) | I examined what a missing HttpOnly flag changed for a PHP session. |
| [Vaccine](writeups/vaccine.md) | A backup exposed application details outside the web interface. |
| [BoardLight](writeups/boardlight.md) | Two virtual hosts, a Dolibarr session, credential reuse and a privileged Linux helper. |

## Linux foundations

[OverTheWire Bandit](writeups/bandit.md) covers identifying file types and comparing repeated records.

## Guided case reviews

| Case | Finding |
| --- | --- |
| [Brutus](writeups/brutus.md) | SSH authentication and an interactive terminal session began at different times. |
| [MangoBleed](writeups/mangobleed.md) | A database directory was staged for sharing. Transfer remained unverified. |
| [Meerkat](writeups/meerkat.md) | An HTTP response could help confirm whether a login attempt succeeded. |
