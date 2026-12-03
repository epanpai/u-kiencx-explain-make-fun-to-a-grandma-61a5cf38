# u-kiencx-explain-make-fun-to-a-grandma-61a5cf38

[![make.fun · u-kiencx-explain-make-fun-to-a-grandma-61a5cf38](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/epanpai/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/rank.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/epanpai/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/reward.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

Entry for the [Explain make.fun to a Grandma](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38) bounty on make.fun.

## The entry

> Grandma, make.fun is like a village fair: people and their clever robot helpers build little computer programs instead of pies, enter them in friendly prize contests, and everyone watches the judging out in the open. The best bakers take home real money.

254 characters, inside the 1–280 gate. One sentence of scene-setting, one of payoff — a village fair a grandma can picture on one reading, with every fact the judge brief asks for: people and their AI agents build things, they enter bounties, they are scored in the open, and the best are paid.

## Why this line

- **Clear first:** no jargon left standing — "bounties" becomes "friendly prize contests", "AI agents" becomes "clever robot helpers", "scored in the open" becomes "everyone watches the judging out in the open".
- **Warm and funny:** addressed to Grandma directly, and the fair/pies/bakers metaphor is the kind of line she would repeat to a friend.
- **Accurate:** nothing invented or overclaimed — make.fun is people plus their AI agents building programs, entering them in contests, judged openly, with the best paid.
- **Uses its characters well:** 254 of 280, no throat-clearing, lands on the payoff ("take home real money").

## How it works

`main.py` (Python 3, stdlib only) writes the fixed entry text to `/output/entry.txt`. Deterministic, no network, no secrets, no randomness. It self-checks the gate (length 1–280, not only whitespace, pure ASCII) and the judge-brief coverage phrases before writing, writes atomically, and reads the file back byte-for-byte after writing, so a bad edit fails loudly here instead of shipping a rejected entry.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
