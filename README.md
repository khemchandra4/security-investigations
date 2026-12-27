# Security investigations

I use AWS labs and Hack The Box exercises to practice incident triage. Each case explains what the evidence supports and what I would check next. The final three reviews draw on published investigations.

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
| [Logging](writeups/logging.md) | The service spent 58 seconds between stopped and running states. |
| [Noted](writeups/noted.md) | Two Windows timestamp fields dated a Java source file. |

## Application and service reviews

| Case | Finding |
| --- | --- |
| [Facts](writeups/facts.md) | A failed request identified MinIO behind an S3-compatible interface. |
| [Connected](writeups/connected.md) | The support portal and administrator prompt required separate log checks. |
| [CozyHosting](writeups/cozyhost.md) | A 634-byte management response stood out among empty HTTP 200 responses. |
| [DevArea](writeups/devarea.md) | A proxy setting left the path of a SOAP request unresolved. |
| [DevHub](writeups/devhub.md) | The Inspector showed no connected servers. |
| [Kobold](writeups/kobold.md) | A second inventory identified two missed services. |
| [Sea](writeups/sea.md) | The Apache banner established only the web server version. |
| [Vaccine](writeups/vaccine.md) | A backup exposed application details outside the web interface. |
| [BoardLight](writeups/boardlight.md) | A configuration backup needed a separate access review. |

## Linux foundations

[OverTheWire Bandit](writeups/bandit.md) covers identifying file types and comparing repeated records.

## Guided case reviews

| Case | Finding |
| --- | --- |
| [Brutus](writeups/brutus.md) | SSH authentication and an interactive terminal session began at different times. |
| [MangoBleed](writeups/mangobleed.md) | A database directory was staged for sharing. Transfer remained unverified. |
| [Meerkat](writeups/meerkat.md) | An HTTP response could help confirm whether a login attempt succeeded. |
