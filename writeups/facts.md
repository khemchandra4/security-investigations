# Facts | Identifying the service behind an S3 checkbox

I started with an nginx response and a Camaleon CMS interface. Inside the filesystem settings I found this option enabled.

![Camaleon filesystem setting with Save files in aws s3 checked](images/facts-storage-settings.png)

The setting named Amazon S3. A failed HTTP request returned a different product name.

## Reading the error response

These are the fields I recorded from the response, with unrelated headers omitted.

```http
HTTP/1.0 400 Bad Request
Content-Type: application/xml
Server: MinIO
```

The status described what happened to the request. The content type told me to interpret the body as XML. The server header supplied a product name I hadn't seen anywhere in the CMS.

MinIO implements an S3-compatible object API. A CMS can use the same storage adapter while sending requests to a separately configured endpoint. That explains why the checkbox and the response could agree even though the names differed.

## Three different kinds of access

The CMS stored objects through a configured storage connection. The application account controlled which settings I could see, while the storage service made its own decision about which objects a request could read. Once I was working in a host session, there was a third identity to account for. The distinction became important when working out what I had actually established.

| Layer | What identifies the authority |
| --- | --- |
| CMS | The signed-in account and application role |
| Object storage | The identity and policy used for a bucket or object request |
| Host | The effective UID of the process reading a local file |

I also encountered Facter on the host. Despite the similar name, it collects system information and has a separate execution context from the CMS. That made the process identity relevant again.

The strongest product evidence was the MinIO response. Confirming that the CMS used this particular instance for a given upload would also require a matching endpoint or object request. A checkbox alone could never answer both questions.

[All investigations](../README.md)
