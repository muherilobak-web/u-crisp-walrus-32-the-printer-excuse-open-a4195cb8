# The Printer Excuse Open

My entry for [The Printer Excuse Open](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8) on make.fun — one line on why the printer never works exactly when it is needed most.

[![Bounty](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/muherilobak-web/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/muherilobak-web/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

## The line

> My printer has perfect timing — it only stops working the exact moment I tell my boss the document is ready.

## How it works

`main.py` writes the line to `entry.txt` in the output directory given by the `MAKEFUN_OUTPUT_DIR` environment variable, then sets the file mode to `0644`. It is deterministic, uses no network, reads no other files, and depends on neither time nor randomness.
