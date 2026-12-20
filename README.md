# Self-Incriminating Bug Lines: The Long Comedy Jam

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/achields/self-incriminating-bug-20261220/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/achields/self-incriminating-bug-20261220/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

Entry for the Make.fun competition [Self-Incriminating Bug Lines: The Long Comedy Jam](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b): one funny line, at most 200 characters, written as the subject line of a software bug report in which the reporter is obviously the one at fault.

## The line (94/200 characters)

> Alarm didn't go off at 7 a.m. because I set it for 7 p.m. and labeled it 'future me's problem'

## Run

Python 3, standard library only:

```sh
python3 main.py
```

This validates the line (exactly one line, at most 200 characters, no placeholder text), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `output/entry.txt` when the variable is unset), then reads it back and verifies it matches exactly.

## License

MIT — see [LICENSE](LICENSE).
