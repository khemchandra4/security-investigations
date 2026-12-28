# DevHub | From MCPJam to the operations service

**Red Team | HTB Machine**

The DevHub homepage linked to an MCP Inspector, an analytics dashboard and a code repository. I identified MCPJam Inspector on port 6274. Its connection screen showed zero servers.

![MCPJam Inspector showing no servers connected](images/devhub-server-state.png)

That count described the Inspector session. Posting a crafted `serverConfig` command to `POST /api/mcp/connect` on port 6274 gave me a shell on DevHub. The identity output showed UID and GID 1001, both named `mcp-dev`, with no supplementary groups.

## Jupyter and the operations server

Both processes used the analyst's Python environment.

```text
analyst  1081  /home/analyst/jupyter-env/bin/python3 /home/analyst/jupyter-env/bin/jupyter-lab --ip=127.0.0.1 --port=8888 --no-browser --notebook-dir=/home/analyst/notebooks --ServerApp.token=[REDACTED]
root     1087  /home/analyst/jupyter-env/bin/python3 /opt/opsmcp/server.py
```

PID `1081` exposed Jupyter's `--ServerApp.token` argument directly in the process table, while PID `1087` ran `/opt/opsmcp/server.py` as `root` from the analyst's Python environment. Trying to read `/opt/opsmcp/server.py` as `mcp-dev` returned `Permission denied`.

Using the recovered token (redacted here), I wrote a WebSocket client for the local Jupyter kernel on port 8888 to obtain a shell as `analyst` and recover the user flag.

## What changed for analyst

The new account could read the operations server source. The file belonged to `analyst:analyst` and had mode `0640`. I could now see why the earlier access check failed and what the root-owned process did.

The Flask service required an API key for both listing and calling tools. The listing returned four entries from `VISIBLE_TOOLS` covering status, services, disk usage and logs. The call handler checked a larger collection that also included `HIDDEN_TOOLS`.

One hidden handler could read a private SSH key. The live process list showed why the service had permission to read that file. The Jupyter PID in the health response was a constant, so I used the process records to check ownership.

I could trace `ops._admin_dump` through the dispatcher even though it was missing from the tool listing. I verified the handler in the source. My last confirmed shell was `analyst`.

[Red Team](../README.md#red-team)
