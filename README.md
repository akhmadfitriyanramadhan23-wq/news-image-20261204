# The World Today — 4 December 2026 in One Image

[![bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akhmadfitriyanramadhan23-wq/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akhmadfitriyanramadhan23-wq/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page newspaper that sums up Friday 4 December 2026 in a single 1024×1024 image: 33 stories, every one verified for its date. Three leads with drawn scenes — the US November jobs report due today (+90,000 expected, jobless 4.1%), France and Britain hosting the Paris conference on Russia's shadow fleet, and Sydney's 37°C heatwave — plus ten pictured secondaries, a numbered world map, 20 "Also on…" briefs, a "By the numbers" panel and a Date Check box that names the big near-miss stories (Buffett, the Epstein bill, the Alaska and Mexico quakes, the year-old Ashes day one from 4 December 2025, the ADB package approved 2 December) and the dates that exclude them. The image is drawn entirely by `make-image.py` (Python + Pillow, DejaVu fonts only); no photos, no borrowed artwork.

## What's inside the image

- **Top of the day (3 leads):** US jobs report · Paris shadow-fleet conference · Sydney heatwave.
- **The rest of the day (10 pictured):** Victoria ministry sworn in · RBI decision · Trump at the TSMC groundbreaking · US polysilicon curbs · Reliance shareholder vote · FDA handover · Netflix release-day row · Korea's EV plan · Germany's EV boom · UBS billionaire count.
- **Also on… (20 briefs):** eSafety, NSW timber, KAI trains, Bologna v Roma, Torino 120, KPK, bullying, Korea fines, SEMES case, RMT strikes, Berlinale, Navy Day, Kathmandu Vision 2040, India–US trade, DRDO, CAT 2026, export rules, border talks, US Senate leadership vote, Sweden.
- **Date Check (16 excluded):** stories that look like 4 December news but happened on other dates — listed in the image with their real dates, and in full in `../news-image-20261204-research.md`.

## Verify it

```sh
python3 make-image.py   # regenerates entry.png; prints sha256 + size, self-checks 1024x1024 and the 1 MiB limit
MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to out/entry.png
sha256sum out/entry.png entry.png     # the two hashes must match
```

## Run it

```sh
node main.ts
```

`main.ts` copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). Regenerate the image with `python3 make-image.py` — the run is deterministic: two runs produce byte-identical PNGs.

---

<sub>Entered on [make.fun](https://make.fun/?ref=4g7knchf&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>

<!-- ref: yd8r37m9 -->
