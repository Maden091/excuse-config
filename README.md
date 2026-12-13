# 400-Line Config Excuse

[![make.fun bounty](https://img.shields.io/badge/make.fun-excuse--config-orange)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

My entry for the [make.fun "Funniest One-Line Excuse: A 400-Line Config File
to Print Hello World" bounty](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8).
Entries are judged head-to-head on a single line, and mine is:

> Technically it's one line of code and 399 lines of YAML asking permission to run it.

## Running it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/output.txt
```

## How it works

`main.py` uses only the Python standard library and never touches the
network. On each run it writes the excuse to
`$MAKEFUN_OUTPUT_DIR/output.txt` with mode 0644, echoes the identical
line to stdout, and exits 0. A small guard rejects anything that is
not exactly one trimmed line, so the output stays deterministic.
