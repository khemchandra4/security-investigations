# Bandit | Why my first count was wrong

**Foundations | OverTheWire | Linux**

In OverTheWire Bandit I needed to find a line that appeared only once. The input looked simple enough to feed straight to `uniq`. The catch was that identical lines could be separated by other values.

## Finding a file by its properties

One level gave me three clues. The file was readable text, exactly **1,033 bytes** long and not executable. I used file metadata to narrow the set before reading any contents. In a directory of local exercise files the two steps look like this.

```sh
find . -type f -size 1033c ! -executable -exec file -- {} +
```

The `c` was easy to miss. Without it, `find` uses blocks as the default size unit. The permission check answers whether the current user can execute the file. It says nothing about the data format. I still needed `file` to identify text.

I ran into the reverse problem in another level. Several files had nearly identical names. One produced an ASCII text classification, while another looked like an executable. Treating every file in that directory as text would have sent binary data straight to the terminal.

## Recreating the problem

Here is a small example using invented values.

```sh
printf '%s\n' cedar elm cedar | uniq -u
```

```text
cedar
elm
cedar
```

I got all three lines. `uniq` compares adjacent records, so each run had length one. Sorting first put the two copies of `cedar` next to each other.

```sh
printf '%s\n' cedar elm cedar | LC_ALL=C sort | uniq -c
```

```text
      2 cedar
      1 elm
```

The count made the behaviour obvious. Switching the last stage to `uniq -u` leaves only `elm`.

## When order is evidence

The same technique works for counting repeated values in logs, with one qualification. Sorting changes the event order. I keep the original chronology and sort a copy of the field I'm counting. That leaves me able to go back and tell whether two identical events happened seconds or days apart.

## Reading the next file layer

Later levels mixed Base64, gzip, bzip2 and tar. I learned to ask what the current bytes represented after every transformation. Decoding Base64 gives bytes. Decompression restores a stream. Extracting an archive recovers its members. A filename can stay misleading through all three operations.

I used the first few bytes as a check on what I had just unpacked. Here is a small example that creates its own data in memory.

```python
import bz2
import gzip

plain = b"example record\n"
outer = gzip.compress(bz2.compress(plain), mtime=0)
inner = gzip.decompress(outer)
print(outer[:3].hex(), inner[:3].hex(), len(bz2.decompress(inner)))
```

```text
1f8b08 425a68 15
```

The first layer starts with the gzip signature and compression method. The next three bytes spell `BZh`, the bzip2 header. After the second decompression I had the original 15 bytes. This is why I checked the data again after every layer.

## Levels 12–19

My local Bandit notes continue through level 19, building directly on those file and stream checks:

| Levels | Technique practiced |
| --- | --- |
| 12 (outer layer) | Reversing a hexdump with `xxd -r` before repeating the `file` → decompress/untar loop (`gzip`, `bzip2`, `tar`). |
| 13–14 | Authenticating with an SSH private key (`ssh -i`) and submitting a token over TCP with `nc localhost 30000`. |
| 15–16 | Sending input over TLS with `openssl s_client`, then scanning `localhost` ports `31000-32000` with `nmap -sC` to locate the TLS listener returning a private key. |
| 17–19 | Comparing two files with `diff`, passing a command directly via SSH to bypass a forced shell exit (`ssh ... "cat ~/readme"`), and running the setuid helper `./bandit20-do`. |

Passwords and keys from the game are intentionally omitted.

[Linux foundations](../README.md#linux-foundations)
