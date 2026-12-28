# DevHub | From MCPJam to the operations service

**Red Team | HTB Machine**

The DevHub homepage linked to an MCP Inspector, an analytics dashboard and a code repository. I identified MCPJam Inspector on port 6274. Its connection screen showed zero servers.

![MCPJam Inspector showing no servers connected](images/devhub-server-state.png)

That count described the Inspector session. When I tested the connection feature, I obtained a shell on DevHub. The identity output showed UID and GID 1001, both named `mcp-dev`. The account had no supplementary groups.

## A file I could see in the process list

I searched the process list for Jupyter. One result caught my attention because the Python interpreter came from the analyst's notebook environment, but the script belonged to the operations service.

```text
root  1087  /home/analyst/jupyter-env/bin/python3 /opt/opsmcp/server.py
```

I kept the owner, PID and command from the process listing. The owner was root. When I tried to read the script as `mcp-dev`, I got `Permission denied`.

I turned to the analytics dashboard and wrote a WebSocket client for the Jupyter notebook kernel. My notes record a shell as `analyst` and recovery of the user flag after that test. I saved the client code and the new shell prompt. The kernel reply is missing from the transcript.

## What changed for analyst

The new account could read the operations server source. The file belonged to `analyst:analyst` and had mode `0640`. I could now see why the earlier access check failed and what the root-owned process did.

The Flask service required an API key for both listing and calling tools. The listing returned four entries from `VISIBLE_TOOLS` covering status, services, disk usage and logs. The call handler checked a larger collection that also included `HIDDEN_TOOLS`.

One hidden handler could return the root SSH private key (`ops._admin_dump` with confirmation and target parameters). The process listing explained how the service had permission to read that file. I also found that the advertised Jupyter PID of 9012 was hardcoded, so I used the process record for ownership evidence.

My saved notes preserve the progression from `mcp-dev` to `analyst` and the hidden-handler source analysis. No root SSH login transcript or `root.txt` output was preserved in my original notes. The key detail in the code was that the service checked two different tool lists: removing an operation from `VISIBLE_TOOLS` left the privileged handler callable through the dispatcher.

[Red Team](../README.md#red-team)
