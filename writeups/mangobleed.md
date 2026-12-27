# MangoBleed | Did a database connection spike lead to host access?

I reviewed CyberJunkie's official walkthrough and D23R's published reconstruction of the MongoDB incident. The evidence below comes from those guides.

| Question | Evidence described by the investigators | How I would report it |
| --- | --- | --- |
| How busy was the database listener? | Connection events in `mongod.log` | Count accepted connections by source and time. Counting the close event again would inflate the result. |
| Did someone reach the operating system? | SSH events in `auth.log` | Identify the accepted account and check whether the session persisted. |
| Did database files leave the machine? | Shell history describes a web server started against the database directory. | Report evidence of staging. A client request and byte count would support a transfer finding. |

[All investigations](../README.md)
