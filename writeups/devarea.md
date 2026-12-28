# DevArea | From an employee report to a root shell

**Red Team | HTB Machine**

The recruitment site gave me little detail about the employee service. Anonymous FTP gave me a copy of `employee-service.jar`. I used Procyon to read the compiled Java and compared it with the service description and a saved SOAP request.

## What the report returned

I opened the JAR as ZIP data and counted **3,959 entries**. Most of that list told me very little about the employee service itself. Restricting the listing to compiled classes in the application's own package left four names.

```python
from zipfile import ZipFile

with ZipFile("employee-service.jar") as jar:
    names = jar.namelist()
    print(len(names))
    for name in names:
        if name.startswith("htb/devarea/") and name.endswith(".class"):
            print(name.rsplit("/", 1)[-1])
```

```text
3959
ServerStarter.class
EmployeeService.class
Report.class
EmployeeServiceImpl.class
```

The interface declared `String submitReport(final Report p0);`. `ServerStarter` paired the `EmployeeService` interface with `EmployeeServiceImpl`, which handled the `Report` object I saw in the request.

The WSDL called the operation `submitReport`. The request grouped the employee name, confidentiality flag, department and content under one argument. In the implementation, `isConfidential()` selected a greeting. Both branches included the employee name and returned the department and report text.

A standard `<!DOCTYPE>` XXE test failed because the XML parser blocked DTD declarations. Inspecting the JAR metadata showed Apache CXF (`cxf-core`, `cxf-rt-databinding-aegis`), so I tested **MTOM/XOP** attachments instead (`multipart/related`, `application/xop+xml`) using `<xop:Include href="file:///..."/>`.

That returned `/etc/passwd` (showing `dev_ryan` and `syswatch`) and `/etc/systemd/system/hoverfly.service`, confirming local file disclosure through the SOAP service without needing `DOCTYPE`.

## Which account ran Hoverfly?

![Hoverfly mode selector with Spy selected](images/devarea-proxy-mode.png)

The dashboard UI screenshot shows Spy mode (my earlier `/api/v2/hoverfly` API query reported `"mode":"capture"`). The systemd unit file answered the privilege question: it named `dev_ryan` as both `User` and `Group`, set `WorkingDirectory=/opt/HoverFly`, and passed Hoverfly's administrative credentials in `ExecStart` (omitted here).

Targeting **Hoverfly v1.11.3** on port 8888, I authenticated via the API and updated middleware (`PUT /api/v2/hoverfly/middleware`), giving a shell as `dev_ryan@devarea`. In `/home/dev_ryan`, I found `syswatch-v1.zip` alongside `user.txt`, and checked `sudo -l`.

## Where the privilege changed

The sudo policy allowed `dev_ryan` to run `/opt/syswatch/syswatch.sh` as root without a password, explicitly excluding `web-stop` and `web-restart`. Inspecting the script showed it depended on a writable `/bin/bash` binary.

My first attempt to overwrite `/bin/bash` directly with `cp` failed with `Text file busy` because my active shell was running from that binary. Switching the session to `sh` (`exec sh`) and writing a small SUID-copy payload into `/bin/bash` via `dd if=/tmp/evil.sh of=/bin/bash` bypassed the error. Running `sudo /opt/syswatch/syswatch.sh --version` executed the payload as root, creating `/tmp/rootbash` with the setuid bit so `/tmp/rootbash -p` dropped into a root shell while the original shell stayed `dev_ryan`.

That difference showed where I gained root access. The restricted Syswatch actions left a privileged execution path that depended on an executable my user could change.

[Red Team](../README.md#red-team)
