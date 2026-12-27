# Facts | Was the CMS using Amazon S3 or an S3-compatible service?

My CMS screenshot seemed to answer the question immediately. In the filesystem settings, the option labeled “Save files in aws s3” was checked. That tells me which storage interface the application was configured to use. It still leaves the service operator open.

## The failed request gave me the better identifier

A separate listener answered my request with HTTP 400, XML content and a `Server: MinIO` header. Even though the request failed, the response supplied the product name I needed. My notes later refer to buckets and backups. In an asset inventory I would record **Camaleon CMS and a MinIO storage endpoint**, and attach the checkbox and response header as separate observations.

To establish that a particular backup went to that endpoint, I would correlate the CMS object key and time with a storage access record. A checked configuration option cannot establish that a transfer completed.

## Further reading

[0xdf's Facts writeup](https://0xdf.gitlab.io/2026/06/06/htb-facts.html)

[All investigations](../README.md)
