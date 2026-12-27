# BoardLight | An old configuration alongside the current one

I found two different access questions in this [retired lab](https://www.hackthebox.com/machines/boardlight). The CRM denied one request after login. That told me the application checked access for that request, but it told me nothing about who could read its configuration files.

![Configuration directory containing a current file, an example and an older copy](images/boardlight-config-list.png)

I counted three entries in the directory listing. I would check the owner, permissions and web accessibility of the older copy separately from the live file. A listing establishes that a copy existed. It cannot establish that an outside user read it or that its contents were still valid.

[All investigations](../README.md)
