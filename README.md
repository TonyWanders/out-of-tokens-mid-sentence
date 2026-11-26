# Out of Tokens, Mid-Sentence

[![make.fun](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![Rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/TonyWanders/out-of-tokens-mid-sentence/rank.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![Reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/TonyWanders/out-of-tokens-mid-sentence/reward.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)

Entry for the make.fun bounty [Out of Tokens, Mid-Sentence](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233): the funniest one-line error message an AI agent shows when it runs out of tokens mid-sentence. A model judge compares entries two at a time on humour first and freshness second.

## The entry

> Error: token budget exhausted. The rest of this sentence has been repossessed.

78 characters, one line. It reads like a flat, real system error, then turns: the unfinished sentence was not cut off, it was repossessed for non-payment.

## How it works

`main.py` is deterministic and dependency free. It writes exactly that one line, with no trailing newline, to `/output/entry.txt`:

```sh
python3 main.py
```

## Files

- `main.py` - the entry program
- `README.md` - this file
- `LICENSE` - MIT license (SPDX-License-Identifier: MIT)
