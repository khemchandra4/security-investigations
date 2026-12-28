# MangoBleed | From 75,260 MongoDB connections to an SSH session

**Blue Team | HTB Sherlock | Guided review**

I followed CyberJunkie's MangoBleed walkthrough and D23R's reconstruction. I wanted to establish how long the burst lasted, when someone gained interactive access and how far the evidence supported a claim of data loss.

## Counting a connection once

The build information in `mongod.log` identified MongoDB 8.0.16. In the investigation of CVE-2025-14847, what stood out was the number of short connections with unusually little client metadata.

| MongoDB event | Meaning | How I counted it |
| --- | --- | --- |
| 22943 | Connection accepted | One opening for the source under investigation |
| 22944 | Connection ended | Match to the opening to measure lifetime |

A client that connects and immediately disconnects leaves its address in both events. Counting both rows would double the total. The connection count uses only `22943`, with `22944` marking the end of a connection.

The investigation counted **75,260 connections in under two minutes**. Even spreading the count over a full 120 seconds gives 627.17 openings per second. That is a lower bound on the average during the burst. It tells me nothing about the peak or how many sockets were open simultaneously.

## Aligning the database and SSH clocks

| 29 December 2025, as reported | Evidence | Interpretation |
| --- | --- | --- |
| 05:25:52 | First identified malicious MongoDB event | Start of observed database activity |
| Before 05:27:52 | End of the reported burst | Upper bound based on its duration |
| 05:40:03 | Interactive SSH session in the authentication records | Host access established |

The first MongoDB event preceded the SSH session by **14 minutes 11 seconds**. The burst lasted less than two minutes, leaving over twelve minutes between its end and the interactive session.

The source address linked the database and SSH records. The timing still leaves a gap in how the operator obtained access. A connection count cannot identify which information a particular response disclosed.

## How far the data moved

The shell history showed the operator starting a Python web server in `/var/lib/mongodb`. That made the directory available for retrieval. The history contains neither a client request nor a response byte count.

The SSH session at **05:40:03 UTC** establishes interactive access. The directory and server command establish staging. I classified this as **host compromise with database files staged for retrieval**. The 75,260 connections measure activity against MongoDB and cannot be converted into a volume of stolen data.

[Blue Team](../README.md#blue-team)
