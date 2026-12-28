# Kobold | A timeout and two missing services

My initial inventory showed nginx and a wildcard certificate. The certificate could cover several hostnames. It couldn't tell me how many applications were running. I went back to the scan transcript to see how much of the host the initial inventory covered.

```text
Not shown: 997 closed tcp ports (reset)
PORT    STATE SERVICE  VERSION
22/tcp  open  ssh      OpenSSH 9.6p1 Ubuntu 3ubuntu13.15 (Ubuntu Linux; protocol 2.0)
80/tcp  open  http     nginx 1.24.0 (Ubuntu)
443/tcp open  ssl/http nginx 1.24.0 (Ubuntu)
```

The three open ports and 997 closed ports accounted for 1,000 checks. My later notes added Arcane, a Docker management interface on port 3552, and PrivateBin on port 8080. I had a record of the first scan and a summary of the second. The difference in coverage gave me a reason to revisit the inventory before treating either service as a recent addition.

## Reading the failed connection

![The Inspector reports a timeout after 20 seconds](images/kobold-timeout.png)

The MCPJam Inspector rendered successfully, yet the connection it attempted timed out after **20 seconds**. I had two different transactions in front of me. My browser had loaded the Inspector. The Inspector still needed a response from the service it was trying to contact.

The error gave me a duration and a failed outcome. It didn't distinguish a network problem from a service that accepted a connection but never completed the exchange.

## Why the shell's group list mattered

The later shell gave me a user ID and a list of groups for the process.

```text
uid=1001(ben) gid=1001(ben) groups=1001(ben),37(operator)
```

The account was `ben` and `operator` was a supplementary group. Docker was absent from this process's group list. An interactive attempt to change group context hung, leaving me without a fresh identity record.

The later notes included a Docker image listing from a separate process. Two entries stood out.

```text
privatebin/nginx-fpm-alpine   2.0.2
mysql                         latest
```

The output showed that the later process could query the daemon. The PrivateBin image also matched an application in the second inventory. An image can remain on disk after a container stops, so I would need a running container record to connect that tag to the live site.

For a host access review, I would compare the group policy with the effective credentials of the process that contacted Docker. The daemon can manage host resources. The original shell's group list alone would have missed the access shown by the later listing.

[All investigations](../README.md)
