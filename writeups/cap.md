# Cap | From a network snapshot to root

**Red Team | HTB Machine | Linux**

My own captures looked empty. The Security Snapshot feature redirected to `/data/2`, and changing that sequential integer to `/data/0` opened a snapshot with 72 packets from another user's session. The application lacked authorization checks verifying capture ownership — an Insecure Direct Object Reference (IDOR).

![The populated dashboard entry has 72 packets](images/cap-snapshot-counts.png)

## The capture with a failed download

Two files were only 24 bytes each, exactly enough for the global PCAP header. The third, `0.pcap`, was 9,935 bytes. In Wireshark I followed the FTP control connection. The interesting reply came well before the file request.

| Frames | What happened |
| --- | --- |
| 36 and 38 | The server asked for a password after receiving the account name. |
| 40 and 42 | The password crossed the network in cleartext. The server replied `230` just 7.389 ms later. |
| 64 and 65 | The file request failed with `550`. |

The pair at 40 and 42 gave me something more useful than a string that looked like a password. I had the server confirming that it accepted that exact value. The later error applied to a different operation. I reconstructed the [full conversation and timing](../cases/cap.md) separately.

## A second login as a Linux user

Testing the reused FTP credentials against SSH succeeded as `nathan`. That established credential reuse independently of the capture: FTP disclosed the secret on the wire, and SSH turned it into an interactive session where I recovered `user.txt`.

## Why a regular account could change identity

Running `getcap -r / 2>/dev/null` showed two effective, inheritable, and permitted (`+eip`) capabilities on Python 3.8:

```text
/usr/bin/python3.8 = cap_setuid,cap_net_bind_service+eip
```

| Capability | Authority given to the process |
| --- | --- |
| `CAP_NET_BIND_SERVICE` | Bind a socket to a privileged port |
| `CAP_SETUID` | Change process user IDs |

`CAP_SETUID` gave a general-purpose interpreter authority to change UID arbitrarily. Running `os.setuid(0)` followed by `os.system("/bin/bash")` spawned a root shell, and I recovered `root.txt`.

[Red Team](../README.md#red-team)
