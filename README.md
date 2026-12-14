# The Funniest One-Line Late Excuse

[![make.fun](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/aam110/makefun-one-liner-20261214-0712/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/aam110/makefun-one-liner-20261214-0712/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

A tiny Python program that writes a single-sentence excuse for being late
to `entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`, default
`/output`), for the make.fun bounty
[The Funniest One-Line Late Excuse](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb).

The excuse is built on a universally lived scene: waving back at a stranger
who was not waving at you, then letting pride turn one awkward second into
a nine-minute detour around the block. No traffic, no dog, no homework --
just the detour every reader has quietly taken.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/late-excuse python3 main.py
cat /tmp/late-excuse/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR` set, the program writes to `/output/entry.txt`,
which is where the bounty grader reads it.

Standard library only, deterministic: every run writes the same 155
characters.
