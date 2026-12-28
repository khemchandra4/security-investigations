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

I tested how the SOAP service handled XML attachments. I decoded one response that contained the host's account list. A second response contained the Hoverfly systemd unit. Both files came from the host, confirming local file disclosure through the SOAP service.

## Which account ran Hoverfly?

![Hoverfly mode selector with Spy selected](images/devarea-proxy-mode.png)

The proxy screen showed Spy mode. The unit file answered a different question. It named `dev_ryan` as both the service user and group and listed `/opt/HoverFly` as the working directory. It also exposed the proxy's administrative credentials.

I used that access to test Hoverfly's middleware. The resulting shell showed `dev_ryan@devarea`, matching the service account. I found a Syswatch archive in the user's home directory and checked the account's sudo policy.

## Where the privilege changed

The policy allowed `dev_ryan` to run Syswatch as root without a password. It explicitly excluded the web stop and restart actions. I reviewed the script and found that my account could also overwrite the Bash executable used by the privileged process.

My first attempt to change Bash failed with `Text file busy`. The later transcript recorded a successful write and a privileged Syswatch run. I checked the identity twice. The original shell still reported `dev_ryan`. The separate shell created during the test reported `root`.

That difference showed where I gained root access. The restricted Syswatch actions left a privileged execution path that depended on an executable my user could change.

[Red Team](../README.md#red-team)
