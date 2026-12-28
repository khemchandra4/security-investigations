# Kobold | A timeout and two missing services

My initial inventory showed nginx and a wildcard certificate. The certificate could cover several hostnames. It couldn't tell me how many applications were running. A second pass added a Docker management interface and PrivateBin to the inventory.

## Reading the failed connection

![The Inspector reports a timeout after 20 seconds](images/kobold-timeout.png)

The MCPJam Inspector rendered successfully, yet the connection it attempted timed out after **20 seconds**. I had two different transactions in front of me. My browser had loaded the Inspector. The Inspector still needed a response from the service it was trying to contact.

The error gave me a duration and a failed outcome. It didn't distinguish a network problem from a service that accepted a connection but never completed the exchange.

## Why the shell's group list mattered

The timeout was one failed attempt. In the later shell, I was working as the operator account. My group review showed Docker membership, but the interactive shell hung when I tried to change group context. That left two distinct pieces of evidence to interpret. The two lists come from different places.

| Observation | What it represents |
| --- | --- |
| Group database entry | Membership configured for the account |
| Supplementary groups of the shell | Group IDs the kernel associates with that process |
| Docker service access | Whether the current process can actually interact with the daemon |

A running process can retain a group list established earlier in its lifetime. Editing the account database does not rewrite the credentials of every existing process. A hung interactive session gave me no output confirming what changed. I could establish the configured membership without assuming that the shell had refreshed its credentials.

The Docker boundary mattered because the daemon manages host resources. I had initially grouped it with the other web interfaces. By the end I was treating access to that daemon as a host privilege question.

[All investigations](../README.md)
