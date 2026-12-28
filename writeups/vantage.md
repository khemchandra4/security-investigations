# Vantage | Finding the same traffic in two captures

**Blue Team | HTB Sherlock**

Two Swift responses on 1 July 2025 carried CSV files just 24 seconds apart. My lab answer said the user file had **28 records**. I went back to the controller capture to check which response contained those records and whether I could tie the request to an authenticated session.

## From the dashboard to Keystone

At 09:40:29 UTC the web server returned a shell script as an attachment (web frame 21260). My lab notes identify the download as the remote-access configuration. At 09:41:44 the controller saw a `GET /identity` in frame 8490. The displayed times are 75 seconds apart. There were already token requests earlier in the capture, so I used that GET as the start of the API activity identified in the lab.

The first response to the GET was HTTP 300 (frame 8492). The stronger sign of authentication came a second later. Frame 8505 posted to `/identity/v3/auth/tokens`, and frame 8589 returned HTTP 201 with an `X-Subject-Token` header. I compared its value locally with the `X-Auth-Token` header on the first CSV request. **They differed.**

## Which token reached object storage?

I indexed the controller responses by the exact value of `X-Subject-Token` and looked up each Swift request in that index. Each request matched a different, more recent Keystone response. The table uses controller frame numbers so the comparison can be followed without exposing any token values.

| Token issued (UTC) | HTTP 201 frame | Swift GET (UTC) | GET frame | Time since issue |
| --- | ---: | --- | ---: | ---: |
| 09:45:22.533885 | 16383 | 09:45:23.060797 | 16398 | 526.912 ms |
| 09:45:46.861743 | 17116 | 09:45:47.435106 | 17139 | 573.363 ms |

That links each request to a specific credential issuance. Two distinct tokens alone cannot tell me how many people were operating the client.

## Counting the records in each response

For frame 16398 I followed the reverse TCP direction from port 8080 back to client port 64883. Frame 16529 returned HTTP 200 with a `text/csv` body. Splitting the TCP payload at the first blank HTTP line left 1,367 bytes, exactly the advertised Content-Length. The header named full name, email and phone number. The file ended with two line feeds, so counting physical lines gave 30.

For the second GET, the first response segment contained only 2,507 of the advertised 2,855 body bytes. Frame 17259 began at the sequence number immediately following the data in 17258. Its 348 bytes completed the body.

With the two HTTP bodies exported as byte strings, I used the same check on both.

```python
import csv
from io import StringIO

def count_records(body, content_length):
    assert len(body) == content_length
    rows = csv.reader(StringIO(body.decode("utf-8")))
    header = next(rows)
    records = [row for row in rows if row]
    assert all(len(row) == len(header) for row in records)
    return len(header), len(records)
```

| Response frames | Body bytes | Columns | Data rows |
| --- | ---: | ---: | ---: |
| 16529 | 1,367 | 3 | 28 |
| 17258 and 17259 | 2,855 | 4 | 50 |

The first file matches the user data described in the lab. Adding the second file's rows to the exposed user count would assume both files describe distinct people. The capture establishes delivery of both bodies to the network observation point. It leaves open what the client saved.

## How closely did the two clocks agree?

The controller file contains 24,368 packet records and the web-server file contains 21,650. Their recorded windows overlap from 09:37:36 to 09:49:58 UTC on July 1, 2025, to the nearest displayed second. Both use Linux cooked capture v2, which matters when locating the IP header.

![Overlapping controller and web server capture windows in UTC](images/vantage-timeline.svg)

I compared IPv4 TCP segments carrying at least 32 bytes of payload. For each, the comparison used source and destination addresses, ports, TCP sequence number and a digest of the payload. There were **48 distinct signatures present in both files**. That gives concrete points where the two records agree, without assuming their clocks were synchronized or printing packet contents. The figure counts signatures, so it shouldn't be read as 48 sessions or 48 user actions.

The 48 shared signatures span **21 endpoint pairs**. Each signature appears once per capture, so the timestamp comparison has one counterpart for every match. The median absolute difference between corresponding records was **0.232 milliseconds**. That supports close timing agreement for this sample. The difference includes the time between observation points as well as any difference between the recording clocks.

## Rebuilding the timing comparison

The first shared segment I found was frame 1505 on the controller and 2373 on the web server. Both carried 244 bytes of TCP data. The controller timestamp was 1,751,362,717,466,359 microseconds since the epoch. The web timestamp was 1,751,362,717,465,869. Subtracting them gives a difference of **490 microseconds** for this segment.

I stripped the 20-byte Linux cooked v2 header, used the IPv4 header length and TCP data offset to find the payload, then matched the segment signatures described above. I kept the direction for that match. Swapping the source and destination would otherwise make a reply look like another request.

The [48 paired observations](../evidence/vantage.csv) use numeric labels in place of addresses. A `flow_id` keeps the direction. A `pair_id` groups the two directions together. Here is the calculation from the repository root.

```python
import csv
from statistics import median

with open("evidence/vantage.csv") as stream:
    rows = list(csv.DictReader(stream))

delta = [abs(int(r["controller_us"]) - int(r["web_us"])) for r in rows]
print(len(rows), len({r["flow_id"] for r in rows}), len({r["pair_id"] for r in rows}))
print(median(delta), "microseconds")
```

```text
48 42 21
232.0 microseconds
```

That resolved an apparent discrepancy in my counts. I had 42 directional flows because each of the 21 endpoint pairs appeared in both directions. The sub-millisecond median is small compared with the 75-second gap in the lab timeline. The packet matches support comparing those two clocks. The packet timestamps alone cannot connect a dashboard user to the later downloads.

## Which file held the 28 records?

The first Swift response contained **28 data rows** and the second contained **50**. Matching each GET to a Keystone token issuance tied each response to its authenticated request. I counted the first file for the user-record question. Adding both bodies gives 78 rows across two files, with no basis for calling them 78 distinct people.

[Blue Team](../README.md#blue-team)
