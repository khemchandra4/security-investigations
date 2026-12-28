# Meerkat | Matching a Suricata alert to an HTTP transaction

I followed DroidForensics' investigation of activity against Bonita. The problem was that a burst of login requests could produce plenty of alerts without answering whether a session had been established.

## Two records for different questions

I started by mapping the fields in a Suricata EVE event to the packet capture.

| EVE field | How I use it in the capture |
| --- | --- |
| `timestamp` | Locate the event after aligning the display timezone. |
| `src_ip`, `src_port`, `dest_ip`, `dest_port` | Identify the connection and reverse the direction for the response. |
| `http.http_method` and `http.url` | Distinguish the login request from other requests on a persistent connection. |
| `flow_id` | Group related EVE events. Wireshark assigns its own stream numbers. |

## Following the response

I kept three questions separate. Did the server receive the form? Did it issue or refresh a session cookie? Did the next request using that session reach an authenticated page?

A 200 response might simply render the login form again. A redirect might lead straight back to it. Even a new session cookie can belong to an anonymous visitor. The useful comparison is the response body and the destination reached by the next request. That is the difference between locating a login attempt and demonstrating a change in application state.

[All investigations](../README.md)
