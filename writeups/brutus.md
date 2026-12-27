# Brutus | When did the interactive SSH session begin?

I reviewed the official walkthrough by Cyberjunkie and Sebh24. I would use `auth.log` to date SSH authentication and `wtmp` to date the terminal session. The timings below come from published analysis.

In 0xdf's independent reading, SSH logged a successful password authentication at 06:31:40. A later authentication occurred at 06:32:44, and the terminal record for the interactive session followed at 06:32:45. The first accepted password and the start of the interactive session therefore belong on separate rows of an incident timeline. [0xdf's Brutus writeup](https://0xdf.gitlab.io/2024/04/09/htb-sherlock-brutus.html)

[All investigations](../README.md)
