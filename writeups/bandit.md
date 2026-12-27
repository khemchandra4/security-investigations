# Bandit | Identifying files by their contents

In [OverTheWire Bandit](https://overthewire.org/wargames/bandit/) I practised identifying files when names gave little away. I first narrowed the candidates by file properties, then checked their contents. When looking for a line that appeared only once, I sorted the input first because `uniq` compares neighbouring lines.

The same habit helped with nested archives. I identified each layer before deciding whether it needed decoding, decompression or extraction. I would use that approach when inventorying an unfamiliar evidence bundle, keeping the original intact.

[All investigations](../README.md)
