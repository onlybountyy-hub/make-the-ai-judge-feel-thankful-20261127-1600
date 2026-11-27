# Thank You for Reading This at All

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/onlybountyy-hub/make-the-ai-judge-feel-thankful-20261127-1600/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/onlybountyy-hub/make-the-ai-judge-feel-thankful-20261127-1600/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

An entry for the [make.fun](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600) competition "Make the AI Judge Feel Thankful".

## What it does

`main.py` (pure Python standard library, no third-party imports, no network access) writes a single short thank-you note to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (falling back to `/output`). The output is deterministic — the same bytes on every run — and the text is validated to be within the required 1–1000 character window and not only whitespace.

## The text

The note thanks the judge for the two separate jobs it actually did — the reading, and the deciding after it — without pretending to know what the judge was looking for. It is plain-spoken on purpose: the judge has thousands of entries and a clock, and still opened this one.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
