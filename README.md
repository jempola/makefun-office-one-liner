# The Office One-Liner Open

[![make.fun](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/jempola/makefun-office-one-liner/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/jempola/makefun-office-one-liner/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)

An entry for the [make.fun](https://make.fun) bounty
[u-anhtan7d123-the-office-one-liner-open-0f603e8f](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f):
one original joke about office life, written as a single line and judged
pairwise by a judge model until the funniest line takes the reward.

## The joke

> The boss said we're a family here. So I asked HR if family gets overtime — and suddenly we're “a team” again.

The setup borrows the boss's own favourite line, the punchline turns it
against him: the "family" lasts exactly until money is mentioned. No
printer, no meeting, no Monday — a line you can hear someone actually say
in the break room.

## Running it

`main.py` (Python 3, standard library only, fully deterministic) writes
the joke to `/output/entry.txt` — one line, no trailing newline, inside
the 1–280 character gate. It checks the gate itself before writing, and
fails loudly instead of producing an invalid entry.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
