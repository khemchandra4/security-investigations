# Facts | Identifying the service behind an S3 checkbox

I started with an nginx response and a Camaleon CMS interface. Inside the filesystem settings I found this option enabled.

![Camaleon filesystem setting with Save files in aws s3 checked](images/facts-storage-settings.png)

The setting named Amazon S3. My service inventory had nginx on port 80 and a Go HTTP server on port 54321. I looked at the response from the second listener to see which application was behind it.

## Reading the error response

These are the fields I recorded from the response, with unrelated headers omitted.

```http
HTTP/1.0 400 Bad Request
Content-Type: application/xml
Server: MinIO
```

The XML body gave me a reason for the rejection. I kept the error code and message and omitted the request and host identifiers.

```xml
<Code>InvalidRequest</Code>
<Message>Invalid Request (invalid argument)</Message>
```

I could identify MinIO from the server header. The body described an invalid argument. I had no evidence of an object permission decision in this response.

MinIO implements an S3-compatible object API. A CMS can use the same storage adapter while sending requests to a separately configured endpoint. That explains why the checkbox and the response could agree even though the names differed.

## What the storage account could see

The AWS CLI transcript used the same host and port as the MinIO response. The bucket listing returned two names, `internal` and `randomfacts`. I had already recorded `randomfacts` in the CMS settings. That match gave me a second reason to associate the storage service with the site.

The listing for `internal` looked like a home directory. These are two lines from the output.

```text
2026-01-08 13:45:13       3900 .bashrc
2026-01-08 13:47:17        807 .profile
```

The timestamps and sizes described objects visible to the storage client. The names alone could have come from a backup. The transcript also recorded a successful download of a private key from that bucket. That established read access to sensitive material. I would review how the key entered object storage and which principals could read it, starting with the bucket policy and object access logs.

| Layer | What identifies the authority |
| --- | --- |
| CMS | The signed-in account and application role |
| Object storage | The identity and policy used for a bucket or object request |
| Host | The effective UID of the process reading a local file |

## A separate decision on the host

In the host session I found a sudo rule for Facter, a system information utility. The file identification output read `facter: Ruby script, ASCII text executable`. I followed the script far enough to see it validate arguments and pass them to a launcher. For a privilege review, I would check what inputs the launcher accepts and who controls them. The rule described authority on the host, separate from the permissions behind the bucket listing.

The matching bucket name and endpoint narrowed down the storage service. To trace a particular upload, I would still need an object key and a matching request in the storage logs.

[All investigations](../README.md)
