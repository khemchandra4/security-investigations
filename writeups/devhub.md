# DevHub | From MCPJam to the operations service

**Red Team | HTB Machine**

The DevHub homepage linked to an MCP Inspector, an analytics dashboard and a code repository. I identified MCPJam Inspector on port 6274. Its connection screen showed zero servers.

![MCPJam Inspector showing no servers connected](images/devhub-server-state.png)

That count described the Inspector session. Posting a crafted `serverConfig` command to `POST /api/mcp/connect` on port 6274 gave me a shell on DevHub. The identity output showed UID and GID 1001, both named `mcp-dev`, with no supplementary groups.

## Two processes worth noting in `ps`

Searching the process list surfaced both the Jupyter Lab server and the root-owned operations service:

```text
analyst  1081  /home/analyst/jupyter-env/bin/python3 /home/analyst/jupyter-env/bin/jupyter-lab --ip=127.0.0.1 --port=8888 --no-browser --notebook-dir=/home/analyst/notebooks --ServerApp.token=[REDACTED]
root     1087  /home/analyst/jupyter-env/bin/python3 /opt/opsmcp/server.py
```

PID `1081` exposed Jupyter's `--ServerApp.token` argument directly in the process table, while PID `1087` ran `/opt/opsmcp/server.py` as `root` from the analyst's Python environment. Trying to read `/opt/opsmcp/server.py` as `mcp-dev` returned `Permission denied`.

Using the recovered token (redacted here), I wrote a WebSocket client for the local Jupyter kernel on port 8888. My notes record a shell as `analyst` and recovery of the user flag after that test, though the kernel reply itself was not preserved in the transcript.

## What changed for analyst

The new account could read the operations server source. The file belonged to `analyst:analyst` and had mode `0640`. I could now see why the earlier access check failed and what the root-owned process did.

The Flask service required an API key for both listing and calling tools. The listing returned four entries from `VISIBLE_TOOLS` covering status, services, disk usage and logs. The call handler checked a larger collection that also included `HIDDEN_TOOLS`.

One hidden handler (`ops._admin_dump`) was coded to accept `{"target":"ssh_keys","confirm":true}` and return the root SSH private key (`/root/.ssh/id_rsa`). The process listing explained how the service had permission to read that file. I also found that the advertised Jupyter PID of 9012 was hardcoded, so I used the live process records (`1081` and `1087`) for ownership evidence.

My saved notes preserve the progression from `mcp-dev` to `analyst` and the hidden-handler source analysis. No root SSH login transcript or `root.txt` output was preserved in my original notes. The key detail in the code was that the service checked two different tool lists: removing an operation from `VISIBLE_TOOLS` left the privileged handler callable through the dispatcher.

[Red Team](../README.md#red-team)
