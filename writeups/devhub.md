# DevHub | A web dashboard, an Inspector and a notebook kernel

The DevHub homepage linked to an MCP Inspector, an analytics dashboard and a code repository. I expected the Inspector to tell me which tools the application was using. This was the first screen I got.

![Inspector showing no servers connected](images/devhub-server-state.png)

## What did zero mean?

I had been treating that screen as an inventory of the whole platform. It described the current Inspector connection. I compared it with the Flask code, the tool registration code and the Jupyter material I had collected.

| Artifact | Question it answered |
| --- | --- |
| Inspector connection view | Was this client connected when I looked? |
| Tool registration code | Which operations did the source mark for advertisement? |
| Handler definitions | Which operations had code behind them? |
| Notebook kernel messages | Was there an execution request and a corresponding result? |

In the Flask source I found handlers beyond the subset listed in the registration code. A function definition can exist without being registered. Registration also says nothing about whether a particular client invoked the function.

## The notebook had its own execution context

The analytics environment used Jupyter. I separated the HTTP connection to the notebook service from the WebSocket exchange with the kernel. That explained why reading the initial HTTP status wasn't enough. Establishing a channel, sending a notebook request and receiving a result are distinct events. The kernel handles computation after the browser connection is established.

My earlier terminal session identified itself as `uid=1001(mcp-dev)`. That output belongs to the shell. Identifying the notebook process owner would take a separate observation inside the kernel. The empty Inspector view and the running service could both be true at the same time.

[All investigations](../README.md)
