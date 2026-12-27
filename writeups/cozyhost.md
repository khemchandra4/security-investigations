# CozyHosting | Reading the response behind a status code

I started with the Cozy Hosting homepage served by nginx. The web discovery output in my February 2024 notes was noisy. Several routes returned HTTP 200 with a body of zero bytes. If I had treated every 200 as an application page, I would have reported results with nothing behind them.

The management index returned 200 **and 634 bytes**. That gave me an actual response to inspect. My next notes cover the dashboard, browser session state and a JSON response. The useful inventory entry was a web application with a management interface. The saved output supported that conclusion more directly than the long list of successful status codes.

The response-size check changed my decision. A status code alone was not enough to call a route useful. The zero-byte entries did not establish that those routes returned application content. The notes document discovery output, not an independently verified application vulnerability or user impact.

[All investigations](../README.md)
