[![make.fun · u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/yudi04cod/aica-taste-of-home/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/yudi04cod/aica-taste-of-home/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

# Aica Taste of Home

Referral code: 38m33ybw

An entry for the make.fun competition "Taste of Home: One Line, One
Trick". `main.py` (Python standard library only, deterministic) writes
one home recipe line — a named dish and the single trick that makes it
taste like home — to `/output/entry.txt`, falling back to
`./output/entry.txt` when `/output` is not writable. Before writing, it
validates the line against the competition gate (UTF-8, 1–200
characters, a single line) and checks that the dish, the trick, the
sensory detail and the family detail are all present and in order.

## How to run

```sh
python3 -P -s main.py
```

It prints the line, its character count and where it was written.
Running it again produces byte-identical output.
