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

## What the service returned

The WSDL named the operation `submitReport`. In the saved SOAP body, an `arg0` element grouped four fields under that operation. I compared their names with the getters in `Report` and the signature in `EmployeeService`.

```java
String submitReport(final Report p0);
```

The interface takes one report and returns a string. In `ServerStarter`, the factory paired that interface with an instance of `EmployeeServiceImpl`. That gave me a reason to follow the implementation when I wanted to understand the response.

The request had `confidential` set to `false`, `department` set to `IT` and `content` set to `test`. The implementation used `isConfidential()` to select a greeting. Both greetings included the employee name. The final line in the decompiled method came after that choice.

```java
return greeting + ". Department: " + report.getDepartment() + ". Content: " + report.getContent();
```

For those field values I would expect the string to start with `Report received from` and end with `. Department: IT. Content: test`. I derived that from the code. The confidentiality flag changed the wording while both branches returned the report text. If I were reviewing what could reach a client or a response log, I would check how the application protects that text separately from the label.

## Why the proxy screenshot mattered

![Hoverfly displaying Spy mode](images/devarea-proxy-mode.png)

The selector on this screen belongs to Hoverfly. The Java code gave me a prediction I could compare with a response captured at the proxy.

The distinction matters when reading a SOAP response. A proxy can participate in the exchange, so seeing XML in a client doesn't establish which component generated it. My saved request identifies the employee operation. The screenshot establishes the proxy mode. I have no shared request identifier linking those two observations.

[All investigations](../README.md)
