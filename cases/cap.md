# Cap | A password exposed in an FTP capture

In the Hack The Box Cap lab, a user could retrieve another user's network snapshot. I wanted to know what that disclosed. In `0.pcap`, the FTP client sent a username and password in cleartext. The server accepted the login.

| File | Packet records | Observation |
| --- | ---: | --- |
| `0.pcap` | 72 | One FTP control connection contains the three frames below. |
| `1.pcap` | 0 | Capture header only. |
| `2.pcap` | 0 | Capture header only. |

The dashboard reports 72 packets, including 69 TCP packets and zero UDP packets. That first number matches the record count in the saved file. The dashboard supplied a cross-check. The FTP fields below came from reading the capture itself.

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

## Incident handoff

Anyone who obtained the snapshot could read a credential that worked at capture time. The capture records the FTP exchange. To identify who *retrieved the snapshot*, I would ask for web access logs showing the authenticated requester, snapshot ID, and download time.

I would rotate the credential, check where else it was used, restrict snapshot downloads to their owners, and replace cleartext FTP. A regression check for the web fix is to sign in as one lab user and verify that a request for the other user's snapshot returns no capture data.

[All investigations](../README.md)
