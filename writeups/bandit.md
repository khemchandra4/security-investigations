# Bandit | Why my first count was wrong

In OverTheWire Bandit I needed to find a line that appeared only once. The input looked simple enough to feed straight to `uniq`. The catch was that identical lines could be separated by other values.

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

[All investigations](../README.md)
