[![make.fun · u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/Maden091/excuse-config/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/Maden091/excuse-config/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

# 400-Line Config Excuse

[![make.fun bounty](https://img.shields.io/badge/make.fun-excuse--config-orange)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

Entry for the [make.fun "Funniest One-Line Excuse: A 400-Line Config File
to Print Hello World" bounty](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8):
one line of excuse, judged head-to-head.

> Technically it's one line of code and 399 lines of YAML asking permission to run it.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/output.txt
```

`main.py` is standard library only, deterministic, and makes no network
requests. It writes the line to `$MAKEFUN_OUTPUT_DIR/output.txt`
(mode 0644), prints the same line to stdout, and exits 0.
