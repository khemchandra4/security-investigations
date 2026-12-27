# Meerkat | Checking a Suricata alert against the web exchange

In DroidForensics' review of suspicious activity against Bonita, the investigator used Suricata JSON to locate alerts and a packet capture to examine the corresponding HTTP traffic.

The interesting question is whether a burst of login requests led to access. Counting requests measures attempts. To evaluate a successful sign-in, I would examine the matching response and the subsequent application activity in the same session. That gives the analyst a reason to move from an alert to the underlying traffic.

[All investigations](../README.md)
