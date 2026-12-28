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
| Notebook client code | What message did the client prepare for the kernel? |

## What the service advertised

I counted four entries in `VISIBLE_TOOLS` in the Flask source. They covered system status, running services, disk usage and recent logs. I then compared the collection used to build the listing with the one used to check incoming requests.

```python
ALL_TOOLS = {**VISIBLE_TOOLS, **HIDDEN_TOOLS}
```

The listing returned `list(VISIBLE_TOOLS.keys())` and counted those same keys. The request handler checked names against `ALL_TOOLS`. Both routes checked for an API key. That left a question for an access review. Which operations could someone with a valid key use? The advertised list alone would undercount the names the handler recognized.

I also checked how the service produced the status it advertised. The health handler returned a fixed response.

```python
return jsonify({"status": "healthy", "uptime": "14d 3h 22m"})
```

The service list likewise contained a fixed entry for Jupyter with PID `9012`. I left that number out of my timeline. The code would return it even if the actual notebook process had restarted.

## The notebook had its own execution context

The analytics environment used Jupyter. In the saved client code, the WebSocket upgrade came before the message with `"msg_type": "execute_request"`. The line `[+] WebSocket connected!` appeared inside a print statement in the script. It showed what the client would report after a successful upgrade.

To establish what the kernel did, I would look for a reply whose parent message ID matched the request and read its execution status. I had the request construction code but no matching reply in the record.

My earlier terminal session identified itself as `uid=1001(mcp-dev) gid=1001(mcp-dev) groups=1001(mcp-dev)`. That output identifies the shell. I would need a process record for the kernel to attribute execution to a Linux account.

[All investigations](../README.md)
