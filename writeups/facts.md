# Facts | From CMS storage to a root shell

**Red Team | HTB Machine**

I found Camaleon CMS 2.9.0 behind nginx. The administration page led me to the filesystem settings, where I found S3 storage enabled and a bucket named `randomfacts`.

![Camaleon filesystem settings with S3 storage enabled](images/facts-storage-settings.png)

## Which service held the files?

These are the fields I recorded from the response, with unrelated headers omitted.

```http
HTTP/1.0 400 Bad Request
Content-Type: application/xml
Server: MinIO
```

The scan identified a Go HTTP server on port 54321. Its response included `Server: MinIO` and an XML error with the code `InvalidRequest`. The header identified the S3-compatible storage service. The error only told me that the service had rejected an argument.

I tested the CMS separately and retrieved the host's account list. Two entries stood out. Both `trivia` and `william` had Bash as their login shell. I kept those names in mind when I returned to the storage settings.

The AWS CLI listed two buckets at the MinIO endpoint. One matched the CMS configuration. The other, `internal`, contained familiar home directory entries including `.bashrc`, `.profile` and an SSH directory. A successful download confirmed that the storage credentials gave me read access to a private SSH key there.

## Which account accepted the key?

I tested the key against both accounts. The successful login was `trivia`. My shell prompt showed `trivia@facts:/home/william` when I read the user flag. The working directory explained where I found the file. The username in the prompt identified the session.

## What Facter could run

The sudo policy allowed `trivia` to run Facter as any user without a password. I inspected the Ruby entry point and saw it pass the processed arguments to a launcher. I wanted to know whether the privileged process would execute a custom fact I supplied.

It did. After the test, the file listing showed that Bash still belonged to root and now had both set-user-ID and set-group-ID permissions. I opened a separate shell and checked its identity. It reported `root`, and I read the root flag from `/root`.

The storage permission gave me access to the key. The host's Facter policy gave me the authority to run my own Ruby code as root.

[Red Team](../README.md#red-team)
