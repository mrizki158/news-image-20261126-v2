# Thursday 26 November 2026 in one picture — v2

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/mrizki158/news-image-20261126-v2/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/mrizki158/news-image-20261126-v2/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One 1024×1024 front page summing up the world's news of **Thursday 26 November 2026** — 38 stories, 9 regions, every one from that day.

## Layout (winner template)

- Big serif date masthead: **THURSDAY 26 NOVEMBER 2026**
- **THE DAY IN UTC** strip — 7 timed events, 02:00–22:00 UTC
- **THE DAY IN NUMBERS** strip — Brent $90.80, Nikkei −2.8%, 490,334 Russian war dead, 77,000 UK net migration, 65 MPH parade gusts, 31 killed in the Cairo fire
- **3 leads** with flat illustrations and number banners: Kim orders tactical nukes spread wider (7 warhead types) · Iran-blamed drone strike kills 2 Italians in Kuwait · Macy's Thanksgiving parade postponed for the first time in 100 years
- **10 small fully-illustrated tiles**: Kyiv mall strike, Pyongyang halts arms to Moscow, US tariffs on 14 economies, Houthi strikes on Saudi ports, first Pakistani astronaut reaches Tiangong, Gaza strikes, Bogor gold-mine flood, UK migration low, Asia chip rout, Sinner out of the Australian Open
- **Bottom band**: pinned world map + dense 3-column index of 25 more stories + DATE CHECK box
- Every story carries an **OFFICIAL / CONFIRMED / REPORTED** verification badge; flat illustration throughout, no photos

## Files

- `entry.png` — the image (1024×1024, ≤1 MiB)
- `main.py` — stdlib-only entrypoint; copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`
- `build_image.py` — deterministic renderer (Pillow) that draws `entry.png` from the story data in this file; two runs are byte-identical
- `LICENSE` — MIT

## Verify

```sh
python3 build_image.py          # regenerates entry.png
python3 build_image.py          # second run: byte-identical
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Sources

Reuters, AP, BBC, Al Jazeera, Euronews, DW, Financial Times, KCNA, ONS, Wall Street Journal — all stories first reported 26 November 2026.

---

Built for [make.fun](https://make.fun/r/qe91xxve) — enter the competition: https://make.fun/c/news-image-20261126
