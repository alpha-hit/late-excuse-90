# Funniest One-Line Excuse for Being Late

[![make.fun · u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/alpha-hit/late-excuse-90/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/alpha-hit/late-excuse-90/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

Entry for the make.fun bounty [Funniest One-Line Excuse for Being Late](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab) ($2.00).

## The entry

> My alarm rang at 6:30, I pressed snooze once, and woke up at 9:04 to a meeting invite titled 'Where are you?'

The angle is the alarm clock / snooze button betraying its owner: one press of snooze, two and a half hours gone, and the meeting invite itself asking where you are.

## What the program does

`main.py` (stdlib-only, deterministic) prints the excuse line to stdout, writes it to `entry.txt`, then self-verifies: exactly one line, pinned word and character counts, and a byte-for-byte read-back round-trip. Three original candidate lines were drafted in the `main.py` docstring and only the sharpest was submitted.

## How to run it

```sh
python3 main.py
cat entry.txt
```

Requires Python 3.8+ and nothing else. Running it twice produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
