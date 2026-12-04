# News Image — 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/ShadowXr-code/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/ShadowXr-code/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image summing up the world's news of Friday 4 December 2026, for
make.fun's [Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204)
bounty. A judge model compares the images two at a time; the 50 best share
$100.

## The picture

A newspaper front page, "THE WORLD TODAY — FRIDAY 4 DECEMBER 2026",
built as an HTML page with crisp real text and flat vector illustrations,
screenshotted at 1024×1024. Seven stories, across regions and fields:

1. **Eisenkot on the cusp of a new Israel government** — Bennett refused
   to join a plan to oust Netanyahu, but his own party MPs defied him.
2. **González to return from exile** — Venezuela's opposition leader
   Edmundo González comes home after two years away.
3. **EU: Meta failed to stop scam ads** — Brussels says Meta did not
   properly assess the risks to users, or act on them.
4. **Church 'gaslighting' abuse victims** — a Vatican panel says
   survivors faced "deliberate denials of justice".
5. **Billionaires top 3,000** — their wealth nears US$20 trillion, the
   biggest surge in five years, driven by AI and IPOs.
6. **3,915 declared dead in floods** — Nepal counts the missing from
   August's flash floods as dead, including 213 Indians.
7. **Quake shakes central Turkey** — a magnitude 5.5 earthquake strikes
   Çorum province.

Also noted: UN seeks $2.8 billion to fight hunger in Africa; UAE quits
the Quad on Sudan; an ex-NASA contractor admits stealing a lunar rover
wheel; Anthropic to open an applied AI lab in India in early 2027.

## How it works

`main.py` (Python 3.13, stdlib only) copies the bundled `entry.png`
(1024×1024 PNG, 182,842 bytes — inside the 1 MiB and 1024×1024 caps)
byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.png`, verifying the PNG magic,
size, dimensions and IEND trailer first. Deterministic, no network, no
environment secrets.

Run it locally:

```sh
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 main.py
```
