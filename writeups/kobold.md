# Kobold | Correcting an incomplete application inventory

My first service inventory missed two listeners. In the later notes I identified a Docker management interface and a PrivateBin instance. The wildcard certificate had suggested that multiple hostnames were possible, but the service responses supplied the application identities. I also recorded an MCPJam Inspector interface.

One screenshot also records a failed test. The Inspector reported a connection timeout after 20 seconds. That entry belongs in the investigation because it rules out counting the attempted connection as a successful one.

This changed what I would hand to a defender. A review limited to the main nginx page would miss separately reachable management software. I would list each observed interface, its purpose and the team responsible for access to it. My notes also record Docker-related group membership on the host. I would review that separately as an operating-system permission.

## Further reading

[m4rthacks, Kobold](https://m4rthacks.net/writeups/hackthebox-kobold-linux)

[All investigations](../README.md)
