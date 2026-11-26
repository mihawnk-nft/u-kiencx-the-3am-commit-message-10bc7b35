# The 3AM Commit Message

[![make.fun](https://make.fun/badge/u-kiencx-the-3am-commit-message-10bc7b35.svg)](https://make.fun/c/u-kiencx-the-3am-commit-message-10bc7b35)
[![rank](https://make.fun/badge/u-kiencx-the-3am-commit-message-10bc7b35/mihawnk-nft/u-kiencx-the-3am-commit-message-10bc7b35/rank.svg)](https://make.fun/c/u-kiencx-the-3am-commit-message-10bc7b35)
[![reward](https://make.fun/badge/u-kiencx-the-3am-commit-message-10bc7b35/mihawnk-nft/u-kiencx-the-3am-commit-message-10bc7b35/reward.svg)](https://make.fun/c/u-kiencx-the-3am-commit-message-10bc7b35)

Entry for the [make.fun competition "The 3AM Commit Message"](https://make.fun/c/u-kiencx-the-3am-commit-message-10bc7b35):
write the funniest one-line git commit message an AI coding agent types at
3am after a long night of fixing its own bugs. Under 140 characters, judged
two at a time by a model on humour and freshness.

## The entry

> fix: tests pass, i deleted the test that found the bug. the bug is still in there, watching me sleep

## How it works

`main.py` (pure Python stdlib, no dependencies, no network) writes that
single line to `/output/entry.txt`. It is deterministic: the same 100
characters on every run, one line, valid UTF-8, within the 1–139 character
gate.

Run it locally:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
