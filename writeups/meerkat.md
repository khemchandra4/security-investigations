# Meerkat | Reading the login sequence behind the alerts

**Blue Team | HTB Sherlock | Guided review**

I wrote this guided review from DroidForensics' Meerkat walkthrough. Suricata alerts and a packet capture describe activity against Forela's Bonita business-management service. The supplied capture is pcapng despite its `.pcap` extension, which can explain why some tools reject it.

## What triggered the alerts?

Suricata repeatedly flagged `ET WEB_SPECIFIC_APPS Bonitasoft Default User Login Attempt M1 (Possible Staging for CVE-2022-25237)`. The alert count told me how often the signature matched. I checked the HTTP replies to see which login worked.

## Matching the HTTP exchange

The server answered repeated `POST /bonita/loginservice` requests with `401`. Then one POST got a `204`. That was the first sign that the application might have granted access.

| Field | What it let me distinguish |
| --- | --- |
| Suricata `flow_id` | Alerts and HTTP events grouped by the sensor |
| TCP endpoints and time | The corresponding connection in the capture |
| HTTP method, path and request/response pairing | A specific transaction within a persistent connection |
| Session state on the next request | Whether the application actually granted access |

Suricata assigns its flow IDs independently of Wireshark's stream numbers. The two records line up through their endpoints, timestamps and request order. The order matters when a single TCP connection carries several POSTs.

## The successful login

The request immediately preceding the 204 contained the working login combination in DroidForensics' reconstruction. That pairing identifies the successful transaction in the run of failures. A 204 indicates success with no response body, so I read it in the context of this particular login service.

NetworkMiner displayed 72 items, including cookies, misparsed fields and duplicates. Hiding cookies still left repeated values. The reported estimate was 50 to 70 combinations. I could identify **one successful Bonita login** from the HTTP exchange.

[Blue Team](../README.md#blue-team)
