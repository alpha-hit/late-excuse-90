# Late Excuse 90 — Round 2

Funniest One-Line Excuse for Being Late — a deterministic one-line entry
(make.fun bounty).

[![make.fun · u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/alpha-hit/late-excuse-90/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/alpha-hit/late-excuse-90/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

## The entry (round 2)

> "I'm late because my GPS rerouted me through a farmer's market, a funeral procession, and a four-goose standoff — and I lost the argument with the geese."

152 characters, 27 words. Round 1 (the alarm/snooze line) ranked 2609 of
2970 — so round 2 takes a completely fresh angle: not the alarm, not the
train, but a GPS that reroutes through a farmer's market, a funeral
procession and a four-goose standoff, and loses the argument with the geese.

## How it works

`main.py` builds the line from a detour ledger (`DETOUR_STOPS`: market,
procession, standoff) plus the verdict, then gates it — one line, exactly
27 words and 152 characters, all three stops present, ending on the
punchline, and none of the burned cliches (snooze, alarm, train, smoke,
traffic, bus). It writes exactly one file, `entry.txt`, into
`$MAKEFUN_OUTPUT_DIR` (mode 0644) and reads it back to verify.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
