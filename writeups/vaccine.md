# Vaccine | What the backup preserved about the web application

My standalone notes identify an FTP service and a file named `backup.zip`. The retained application files include `index.php` and a stylesheet. I also saved a web request, and my notes record a PostgreSQL 11 configuration path.

Together these explain the system I was looking at. A file-transfer service exposed a backup, the PHP application handled web requests, and the notes identify a database behind it. The backup mattered because it preserved implementation details outside the running web interface. The request is a separate record of a browser interaction.

For the handoff I would inventory backup locations and check who can retrieve them.

[All investigations](../README.md)
