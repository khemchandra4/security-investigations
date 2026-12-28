# Meerkat | Reading the login sequence behind the alerts

Guided review based on DroidForensics' Meerkat walkthrough. Suricata alerts and a packet capture describe activity against Forela's Bonita business-management service. The supplied capture is pcapng despite its `.pcap` extension, which can explain why some tools reject it.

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

A sensor flow ID and a Wireshark stream number are assigned independently. I would match the endpoints and timestamps first, then use HTTP transaction order to keep a response from being assigned to the wrong POST.

## Why the totals differed

NetworkMiner showed 72 entries in its Credentials view. The list included cookies, incorrectly parsed values and repeated entries. Hiding the cookies still left duplicates. The resulting estimate was 50 to 70 combinations. Counting requests, extracted entries and distinct combinations answers three different questions.

[All investigations](../README.md)
