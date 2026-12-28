# DevArea | Following a report submission from XML to Java

The homepage advertised recruitment services. What finally explained the application was a combination of three artifacts I had collected separately. I had an employee-service JAR, an XML request containing `employeeName` and a screenshot of Hoverfly.

## Reading the archive without running it

I used Procyon to inspect the compiled Java code. To show how I separated the application from its dependencies, I later opened the JAR as ZIP data and counted **3,959 entries**. Most of that list told me very little about the employee service itself. Restricting the listing to compiled classes in the application's own package left four names.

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

That made the WSDL much easier to read. I could compare the service contract with the interface and implementation names. The SOAP body placed `employeeName` inside `submitReport`. Reading just the field name would have been misleading. The enclosing operation identified a report submission, and the field described one part of that report. The class list gave me a place to look for the implementation, while the WSDL described the message a client could send.

## Why the proxy screenshot mattered

![Hoverfly displaying Spy mode](images/devarea-proxy-mode.png)

I had initially treated the SOAP service and the proxy as one application because both appeared during the same investigation. The selector on this screen belongs to Hoverfly. It describes how the proxy handles traffic. It says nothing about the Java service's business logic.

The distinction matters when reading a SOAP response. A proxy can participate in the exchange, so seeing XML in a client doesn't establish which component generated it. My saved request identifies the employee operation. The screenshot establishes the proxy mode. I have no shared request identifier linking those two observations.

[All investigations](../README.md)
