# MangoBleed | Counting connections and establishing what left the host

I followed CyberJunkie's walkthrough and D23R's reconstruction of the MongoDB incident. The investigation spans three types of activity that are easy to collapse into one story. I rebuilt the sequence by asking what each log actually records.

## Counting connection lifecycles

A database connection can generate an acceptance event, several messages about the client and a closing event. Counting every line mentioning a remote address would count the same client interaction several times.

For example, two accepted connections followed by one closure produce three lifecycle events. The number opened is two. The net change is one. The total still open depends on how many were active before the window began.

That distinction matters in `mongod.log`. I used the acceptance event as the unit for a connection count and treated the connection identifier as the way to associate later events with that opening.

## Moving from database traffic to a host session

An accepted database connection only establishes that the listener took the connection. The evidence for operating-system access came from SSH authentication in `auth.log`. I kept that timestamp separate from the database spike because the two services authenticate independently.

## Staging and transfer

The shell history described a web server started against a database directory. That establishes a way the files could have been served. A completed transfer would leave different evidence, such as a client request, a successful response and a byte count consistent with the requested content.

I placed the directory exposure on the timeline as staging. The material I reviewed didn't establish how much data a client actually received.

[All investigations](../README.md)
