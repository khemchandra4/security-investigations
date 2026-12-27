# DevHub | Separating the web application from its tools

My DevHub notes began at a web homepage. As I read the service and source material, three components emerged. I found Flask application code, a Jupyter environment and an MCP tool interface. The tool listing and the operations mentioned in source did not give identical inventories.

The homepage capture lists an MCP Inspector, an Analytics Dashboard and a Code Repository. When I opened the Inspector, the saved screen said there were no servers connected. The separate screenshot of the add-server form shows a configuration option. It does not record a successful connection.

For the review I would record a tool as advertised when it appears in a listing, implemented when I find its handler in source, and observed in use only when there is a corresponding request and result. That distinction matters for deciding which component's logs to request.

[All investigations](../README.md)
