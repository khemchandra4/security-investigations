# Meerkat | Reading the login sequence behind the alerts

**Blue Team | HTB Sherlock | Guided review**

I wrote this guided review from DroidForensics' Meerkat walkthrough. Suricata alerts and a packet capture describe activity against Forela's Bonita business-management service. The supplied capture is pcapng despite its `.pcap` extension, which can explain why some tools reject it.

## Alert context, then transaction evidence

One recurring Suricata signature is `ET WEB_SPECIFIC_APPS Bonitasoft Default User Login Attempt M1 (Possible Staging for CVE-2022-25237)`. It points toward the Bonita login surface and the vulnerability investigation. Counting those alerts measures signature matches.

## Matching the HTTP exchange

In the capture, repeated `POST /bonita/loginservice` requests receive `401` responses, then the pattern breaks with another login POST followed by `204`. A 204 has no response body, so its significance is the break from the repeated 401 failures. I treated the 204 as a candidate change in session state.

| Field | What it let me distinguish |
| --- | --- |
| Suricata `flow_id` | Alerts and HTTP events grouped by the sensor |
| TCP endpoints and time | The corresponding connection in the capture |
| HTTP method, path and request/response pairing | A specific transaction within a persistent connection |
| Session state on the next request | Whether the application actually granted access |

Suricata assigns its flow IDs independently of Wireshark's stream numbers. The two records line up through their endpoints, timestamps and request order. The order matters when a single TCP connection carries several POSTs.

## The successful login

The request immediately preceding the 204 contained the working login combination in DroidForensics' reconstruction. That pairing identifies the successful transaction in the run of failures. A 204 indicates success with no response body, so I read it in the context of this particular login service.

NetworkMiner displayed 72 extracted items, including cookies, misparsed fields and duplicates. Even after hiding cookies the list contained repeated values. The reported estimate of 50 to 70 combinations answers a different question. My finding is **one identified successful Bonita login**. Reporting 72 distinct attempts from that list would overcount the evidence.

[Blue Team](../README.md#blue-team)
