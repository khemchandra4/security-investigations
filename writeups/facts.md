# Facts | From CMS storage to a root shell

**Red Team | HTB Machine**

I found Camaleon CMS 2.9.0 behind nginx. Escalating a regular CMS user to administrator via mass assignment (`&password[role]=admin` sent to the user-profile `updated_ajax` endpoint) unlocked the administration interface, where the filesystem settings showed S3 storage enabled and a bucket named `randomfacts`.

![S3 storage checkbox enabled in Camaleon filesystem settings](images/facts-storage-settings.png)

## Which service held the files?

These are the fields I recorded from the response, with unrelated headers omitted.

```http
HTTP/1.0 400 Bad Request
Content-Type: application/xml
Server: MinIO
```

The scan identified a Go HTTP server on port 54321. Its response included `Server: MinIO` and an XML error with the code `InvalidRequest`. The header identified the S3-compatible storage service. The error only told me that the service had rejected an argument.

Using the authenticated arbitrary file read in Camaleon CMS 2.9.0 (**CVE-2024-46987**), I retrieved `/etc/passwd`. Two entries stood out: both `trivia` and `william` had `/bin/bash` as their login shell. I kept those names in mind when I returned to the storage settings.

The AWS CLI listed two buckets at the MinIO endpoint (`http://facts.htb:54321`). One matched the CMS configuration. The other, `internal`, contained home-directory entries including `.bashrc`, `.profile`, and `.ssh/id_ed25519`. Downloading the key confirmed the storage credentials granted read access to that bucket.

## Which account accepted the key?

The downloaded `id_ed25519` key was passphrase-protected. Converting it with `ssh2john` and cracking it with `john` (`rockyou.txt`) recovered the passphrase (omitted here). Testing the key against both accounts failed for `william` and succeeded for `trivia`. My shell prompt showed `trivia@facts:/home/william` when I read `user.txt` — the working directory explained where the file sat, while the prompt identified the session.

## What Facter could run

The sudo policy allowed `trivia` to run `/usr/bin/facter` as `ALL` without a password. Checking `/usr/bin/facter` showed a Ruby entry point launching `Facter::OptionsValidator` and `cli_launcher`. Supplying a custom fact directory (`--custom-dir=/tmp/exploit_facts/`) executed my Ruby fact (`chmod +s /bin/bash`) as root.

After running the custom fact, `ls -al /bin/bash` showed Bash still owned by root with both set-user-ID and set-group-ID bits set. Running `bash -p` yielded a root shell, and I read the root flag from `/root`.

The storage permission gave me access to the key. The host's Facter policy gave me the authority to run my own Ruby code as root.

[Red Team](../README.md#red-team)
