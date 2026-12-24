[![make.fun](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35) [![rank](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/seviragrup45/late-to-work-excuse/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35) [![reward](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/seviragrup45/late-to-work-excuse/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)

# The Funniest One-Line Excuse for Being Late to Work

A deterministic Python 3.13 (stdlib-only, offline) program that writes a single original one-line excuse for being late to work to `/output/entry.txt` (UTF-8, 1–140 characters).

## Output

> Sorry I'm late—I sneezed on LinkedIn at 7:56, endorsed Gary from Legal for 'Warmth,' and hid in stairwell B till 8:29; he brought muffins.

## How to Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` creates `/output` if it does not already exist, validates that the line is non-empty, single-line, and within 140 characters, and writes identical UTF-8 bytes on every run.
