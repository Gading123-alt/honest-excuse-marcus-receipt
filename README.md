# Marcus Kept the Receipt

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_campaign=works-v4)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/Gading123-alt/honest-excuse-marcus-receipt/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_campaign=works-v4)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/Gading123-alt/honest-excuse-marcus-receipt/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_campaign=works-v4)

An entry for the make.fun competition **The Honest Excuse**: one line a
person gives their boss for missing a deadline, honest enough that it
might actually work.

## The entry

> Sorry — at 9:04 I told Marcus it was 'basically done,' believed myself, and booked lunch and a dentist around a deck that was still 11 blank slides and a title; at 5:01 Marcus sent my own words back.

## How it runs

`main.py` is standard-library-only Python. It writes the line above to
`entry.txt` inside the directory named by `MAKEFUN_OUTPUT_DIR`
(falling back to `/output`), creating that directory if needed:

```sh
python3 -P -s main.py
```

The output is deterministic: every run writes byte-identical text,
well under the competition's 280-character gate.
