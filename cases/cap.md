# Cap | A password exposed in an FTP capture

In the Hack The Box Cap lab, a user could retrieve another user's network snapshot. I wanted to know what that disclosed. In `0.pcap`, the FTP client sent a username and password in cleartext. The server accepted the login.

| File | Packet records | Observation |
| --- | ---: | --- |
| `0.pcap` | 72 | One FTP control connection contains the three frames below. |
| `1.pcap` | 0 | Capture header only. |
| `2.pcap` | 0 | Capture header only. |

The dashboard reports 72 packets, including 69 TCP packets and zero UDP packets. That first number matches the record count in the saved file. The dashboard supplied a cross-check. The FTP fields below came from reading the capture itself.

![Dashboard with 72 packets, 69 TCP and zero UDP](../writeups/images/cap-snapshot-counts.png)

## Packet evidence

![FTP conversation showing the sequence of commands and the success reply](images/cap-login.svg)

| Frame in original file | Direction | FTP field |
| ---: | --- | --- |
| 36 | Client to server | `USER` followed by the account name |
| 40 | Client to server | `PASS` followed by the readable password |
| 42 | Server to client | `230` (login successful) |

To repeat the check with the lab's original file, open `0.pcap` in Wireshark and apply the display filter below. Follow the TCP stream for frame 40 to check that the reply came back on the same connection. The table omits both credential values.

```text
tcp.port == 21 && (ftp.request.command == "USER" || ftp.request.command == "PASS" || ftp.response.code == 230)
```

## Reconstructing the login

I expanded the display filter to `tcp.port == 21` to see the replies between those three frames. I used frame 36 as time zero so the delay between entering a username and sending a password would be easy to spot.

| Frame | Relative time | Control channel |
| ---: | ---: | --- |
| 34 | -1.499605 s | 220, service ready |
| 36 | 0 | USER |
| 38 | +0.000130 s | 331, password required |
| 40 | +1.298498 s | PASS |
| 42 | +1.305887 s | 230, login accepted |

The server took **7.389 ms** to return 230 after PASS. The longer pause was on the client side, between the prompt and the password. That distinction matters when reading a packet list with interleaved acknowledgements. The reply at frame 38 meant the server needed another step. Frame 42 established that the login succeeded.

## From the capture to the host

The dashboard had exposed a capture belonging to another session. The FTP conversation then exposed a working password. My successful SSH login established a third problem, reuse across services. Nothing in the FTP packets alone could have told me SSH would accept it.

## Why the Python interpreter mattered

With SSH access established, I compared my account privileges with the capabilities assigned to individual executables. The permission that stood out on the host was `CAP_SETUID` on a Python interpreter. Linux can give an executable a specific privilege through file capabilities. This one lets a process change user IDs. On a general-purpose interpreter, the process can be running code supplied by its caller.

That explained the final change to root in my lab. The earlier steps had each depended on an account accepting a credential. This one depended on authority attached to an executable. Fixing the dashboard would protect future downloads while leaving the interpreter's permissions unchanged.

[All investigations](../README.md)
