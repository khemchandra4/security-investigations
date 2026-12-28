# Cap | From a network snapshot to root

**Red Team | HTB Machine | Linux**

My own captures looked empty. The dashboard still had a snapshot with 72 packets, and I could open it from a different session. That was the first failure on Cap. The application kept separate records for different captures but let me read a record that belonged to someone else.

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

My SSH session succeeded with the same account details. That established reuse independently of the capture. FTP and SSH had different jobs here. One disclosed a secret on the wire and the other gave me an interactive session on the machine. I recovered the user flag under that account.

## Why a regular account could change identity

I found two file capabilities assigned to the Python 3.8 interpreter. At first the networking capability looked like a good fit for a machine built around packet capture. Its actual scope was much narrower.

| Capability | Authority given to the process |
| --- | --- |
| `CAP_NET_BIND_SERVICE` | Bind a socket to a privileged port |
| `CAP_SETUID` | Change process user IDs |

Binding a socket and reading packets are different operations. More importantly, neither explains a change of user. The second capability did. Linux had assigned that authority to a general-purpose interpreter, so the privilege applied to the process interpreting my code.

My session reached UID 0 and I recovered the root flag. No second administrator password was involved. The dashboard exposed the capture, reuse got me a user session, and the interpreter supplied the authority for the final identity change.

[Red Team](../README.md#red-team)
