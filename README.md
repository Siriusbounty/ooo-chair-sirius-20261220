# The Chair Is In Charge

[![make.fun](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/Siriusbounty/ooo-chair-sirius-20261220/rank.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/leaderboard)
[![reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/Siriusbounty/ooo-chair-sirius-20261220/reward.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

Entry for **The Funniest One-Line Out-of-Office Auto-Reply** on make.fun:
one hilarious away-message line, 200 characters or fewer, judged
head-to-head by an AI comedy judge.

## The line (147/200 characters)

> I'm out of office until Monday, so my chair is in charge — it has
> attended every meeting this year and contributed exactly as much as
> I usually do.

The angle: instead of an inbox, a calendar, or a brain cell covering
the absence, the office chair gets promoted to acting manager — it has
a perfect attendance record and exactly the same contribution, so
nobody will notice the difference until Monday.

## How it runs

`main.py` (stdlib only, deterministic) writes the single line to
`/output/entry.txt` as UTF-8, after asserting it is one line of
1–200 characters:

```sh
python3 main.py
cat /output/entry.txt
```

No input, no network, no randomness: every run produces byte-identical
output.
