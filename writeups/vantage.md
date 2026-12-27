# Vantage | Finding the same traffic in two captures

The turning point in this OpenStack investigation was a shift from dashboard activity on the web server to API activity on the controller. My lab responses place the download of a remote-access configuration at 09:40:29 UTC on July 1, 2025. The first recorded controller API interaction followed **75 seconds later**. The gap gave me a window to look for in both captures.

## From web activity to object storage

The dashboard login history gave the investigation a starting point. On the controller side, two services played different roles. Keystone handled identity and authorization, while Swift exposed object storage. Enumerating containers described what the account could see. The later download was stronger evidence of data access.

My responses place that download at 09:45:23 UTC, **3 minutes 39 seconds after the first API interaction**. The file contained 28 user records. That number describes the contents of the observed file. The later creation of a privileged cloud account raised a separate concern. Access could persist beyond the original session.

These event times come from my completed lab responses. The packet comparison below is a separate check that both capture points saw overlapping traffic.

The controller file contains 24,368 packet records and the web-server file contains 21,650. Their recorded windows overlap from 09:37:36 to 09:49:58 UTC on July 1, 2025, to the nearest displayed second. Both use Linux cooked capture v2, which matters when locating the IP header.

## Comparing the captures

![Overlapping controller and web server capture windows in UTC](images/vantage-timeline.svg)

I compared IPv4 TCP segments carrying at least 32 bytes of payload. For each, the comparison used source and destination addresses, ports, TCP sequence number and a digest of the payload. There were **48 distinct signatures present in both files**. That gives concrete points where the two records agree, without assuming their clocks were synchronized or printing packet contents. The figure counts signatures, so it shouldn't be read as 48 sessions or 48 user actions.

The 48 shared signatures span **21 endpoint pairs**. Each signature appears once per capture, so the timestamp comparison has one counterpart for every match. The median absolute difference between corresponding records was **0.232 milliseconds**. That supports close timing agreement for this sample. The difference includes the time between observation points as well as any difference between the recording clocks.

[All investigations](../README.md)
