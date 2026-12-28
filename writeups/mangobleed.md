# MangoBleed | From 75,260 MongoDB connections to an SSH session

I followed CyberJunkie's MangoBleed walkthrough and D23R's reconstruction. I wanted to establish how long the burst lasted, when someone gained interactive access and how far the evidence supported a claim of data loss.

## Counting a connection once

The build information in `mongod.log` identified MongoDB 8.0.16. The investigation concerned CVE-2025-14847. The useful signal was a large number of very short connections with unusually little client metadata.

| MongoDB event | Meaning | How I counted it |
| --- | --- | --- |
| 22943 | Connection accepted | One opening for the source under investigation |
| 22944 | Connection ended | Match to the opening to measure lifetime |

Imagine one client opens a connection and immediately closes it. The address appears twice. Counting every occurrence would turn that single connection into two. On a busy listener, other events can mention the same address as well. I used acceptance as the unit for volume and treated the close time as a separate measurement.

The investigation counted **75,260 connections in under two minutes**. Even spreading the count over a full 120 seconds gives 627.17 openings per second. That is a lower bound on the average during the burst. It tells me nothing about the peak or how many sockets were open simultaneously.

## Aligning the database and SSH clocks

| 29 December 2025, as reported | Evidence | Interpretation |
| --- | --- | --- |
| 05:25:52 | First identified malicious MongoDB event | Start of observed database activity |
| Before 05:27:52 | End of the reported burst | Upper bound based on its duration |
| 05:40:03 | Interactive SSH session in the authentication records | Host access established |

Subtracting the first timestamp from the last gives **14 minutes 11 seconds**. It would be easy to describe that whole period as sustained database traffic. The reported burst occupied less than two minutes of it. Even using the upper bound leaves over twelve minutes before the interactive session.

The source address linked the database and SSH records. The timing still leaves a gap in how the operator obtained access. A connection count cannot identify which information a particular response disclosed.

## What the shell history established

The shell history showed a web server started against a database directory. I treated that as staging. The command describes what the operator made available. A client request and a response carrying the expected number of bytes would answer the separate question of whether anyone retrieved it.

That gave me three measurements with different units. The database log counted opens, the SSH records dated an interactive session, and the shell history identified a directory. None of those quantities measures bytes transferred to an outside client.

[All investigations](../README.md)
