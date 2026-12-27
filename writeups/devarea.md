# DevArea | Separating the employee service from its proxy

I began at a recruitment site. Its homepage described a service connecting businesses with developers. The banner told me what a visitor was meant to do there. It gave me no basis for assigning the separate SOAP and proxy responses to the same component.

## Matching the request to the application

The lab materials include the employee-service Java archive, a class listing and a normal SOAP request. The `employeeName` field in that request tied the XML to the employee application described in the WSDL notes. A different browser capture shows Hoverfly's mode selector with **Spy** selected.

That was the distinction worth recording. The employee application's contract describes the data a client sends. The Hoverfly screen establishes which mode the proxy displayed at capture time. It takes request logs to identify a specific message that actually crossed the proxy.

For an incident handoff I would ask the application owner for the employee request time and correlation ID, then ask the proxy owner for the corresponding entry.

## Further reading

[Official retired-machine synopsis](https://www.hackthebox.com/machines/devarea)

[All investigations](../README.md)
