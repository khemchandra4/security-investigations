# Kobold | What Docker access meant for ben

**Red Team | HTB Machine**

My first scan showed SSH and nginx on ports 80 and 443. The preserved Nmap transcript covers 1,000 TCP ports, including 997 closed ports. My summary notes also record a full-port scan finding Arcane on port 3552 and PrivateBin on port 8080 (that raw `-p-` output was not preserved locally).

The certificate covered subdomains of `kobold.htb`. My notes list `mcp.kobold.htb` (confirmed HTTP 200 in `ffuf_subdomains.json`) and `bin.kobold.htb` (PrivateBin, recorded in summary notes rather than the saved `ffuf` JSON).

## A timeout in the Inspector

![MCPJam Inspector reporting a connection timeout after 20 seconds](images/kobold-timeout.png)

The Inspector loaded in my browser. Its attempt to connect to a server timed out after 20 seconds. That message described the connection the Inspector was trying to make.

I tested **CVE-2026-23744** (`GHSA-232v-j27c-5pp6`) against `/api/mcp/connect`, which accepted an unauthenticated request and gave a shell as `ben`. Separately, testing PrivateBin (`privatebin/nginx-fpm-alpine:2.0.2`, **GHSA-g2j9-g8r5-rg82**) returned HTTP 500 without proving config-file disclosure.

## The group list and the daemon

I checked the shell's identity before looking at Docker.

```text
uid=1001(ben) gid=1001(ben) groups=1001(ben),37(operator)
```

The shell listed `operator` as its only supplementary group; `docker` was absent. An interactive `newgrp` attempt hung, so my notes ran `sg docker -c` to execute commands under the `docker` group in a separate process (the preserved notes do not include `/etc/group` or the mechanism allowing `operator` to switch to `docker`).

That process successfully listed local images. I saw MySQL and `privatebin/nginx-fpm-alpine` tagged `2.0.2`. The daemon had accepted the request despite the group list I had seen in the original shell.

## Reading the host's root directory

I used a container running as root to inspect the host filesystem. The directory listing showed the host's root home directory with mode `0700` and a 33-byte `root.txt` owned by root. I read the flag from inside the container.

The original shell identified me as `ben`. The successful read showed how much authority I could exercise through Docker. My terminal record confirms access to the protected host file from the container.

[Red Team](../README.md#red-team)
