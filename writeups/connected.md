# Connected | What the FreePBX portal actually exposed

I compared three browser views. The first is a FreePBX landing page with separate entries for administration, the user control panel, the operator panel and support. That identified the application more precisely than the Apache response in my service inventory.

## Following the administration and support entries

The second screenshot shows a credential prompt over the landing page. The third shows a Sangoma customer-support sign-in page. These screens mattered because a transcript of redirects could make both destinations look like parts of the same authenticated session. The captured views show two different sign-in contexts. Neither screenshot records an accepted administrator login.

For a handoff I would name the interface in question and request its own authentication logs. A support-site visit and an administrative login would be separate timeline events.

## Further reading

[0xdf's Connected investigation](https://0xdf.gitlab.io/2026/12/12/htb-connected.html)

[All investigations](../README.md)
