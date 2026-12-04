# The World in One Day — Friday 4 December 2026 (v2)

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/adelbudi88-crypto/news-image-20261204-v2/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/adelbudi88-crypto/news-image-20261204-v2/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A make.fun news-image entry: one 1024×1024 newspaper front page summing up
the world's news of Friday 4 December 2026, drawn procedurally with
Python + Pillow (bundled DejaVu fonts, no network, no downloaded photos).

## The day in 30 stories

13 drawn-scene panels plus 17 more in the ALSO list:

1. **First 500 troops for Gaza force** — a US-led force deploys its first
   troops over 60 days; Israel approved the deployment.
2. **Kyiv holds Day of Mourning as Zelenskyy seeks interceptors** — mourning
   Friday after three days of strikes killed 13+.
3. **Tehran claims more tankers hit sea mines in Hormuz** — the IRGC claimed
   a tanker caught fire on a naval mine; monitors have not verified it.
4. **Kim heads home as China state visit ends** — leaves Tianjin by private
   train early Friday; a first state visit to China in 40+ years.
5. **Huang grilled for 3 hours in Senate over China chips** — senators call
   the Nvidia chief a liar; he admits he "should have been more careful".
6. **Gaza storm floods 2,800 shelters, 20,000 tents** — storm since 2 Dec.
7. **Chess: Sindarov leads Gukesh 5–3** — Game 9 in Geneva at 15:00 CET.
8. **US Nov jobs due: +86K expected** — the last data before the Fed decides.
9. **General strike halts rail, transit & schools in Italy** — a 24-hour
   nationwide walkout.
10. **Brent crude falls to about $93 a barrel** — down 2.2% to $93.18.
11. **UN seeks $2.8bn to fight hunger in the Horn** — Guterres appeals.
12. **Court rules Woolworths ran illusory discounts** — the grocer hiked
    prices briefly before "Prices Dropped" promos.
13. **England hits record early-Dec flu admissions** — daily patients averaged
    3,834, straining NHS hospitals.

Plus 17 more in the ALSO list (14–30), a 6-number stat bar, a world map
with pins 1–13, a timed-events strip, and a DATE CHECK of stories that are
not 4 December (Buffett and Caine died 1 Dec, Kyiv mall strike 3 Dec,
Çorum quake 3 Dec, UAE left the Sudan Quad 2 Dec, and more).

## What changed in v2

- A timed-events strip under the masthead: 00:15 Gaza force, 04:50 Gaza
  floods, 13:30 GMT US jobs report, 15:00 CET Chess Game 9, 07:00 press time.
- Seven fresher lead stories (Gaza force troops, Kyiv Day of Mourning, the
  Hormuz mine claim, US jobs, the Italy strike, the Woolworths ruling, and
  England's flu record) replacing weaker leads from v1.
- A big-number stat bar: 500 / 2,800 / +86K / 13+ / €112bn / 5–3.
- WHY IT MATTERS on all 13 panels, plus status badges on every story
  (CONFIRMED, REPORTED, OFFICIAL, CLAIM, TODAY, FORECAST).
- A red-outlined DATE CHECK box naming what was left out and why.

## How it is built

- `draw.py` renders `entry.png` (1024×1024, ≤1 MiB) from vector shapes and
  text only. A text registry refuses to build if any text leaves the canvas
  or two strings from different groups overlap; a self-check refuses to
  build if the story/region/source counts disagree with the data.
- `main.py` is the entry program: it draws the same page at run time with
  `draw.render()` when Pillow is available, and otherwise copies the
  pre-rendered `entry.png` bundled here. Either path writes byte-identical
  output across runs.
- `fonts/` holds the DejaVu fonts the renderer uses (DejaVu license).

## Verify

```sh
python3 draw.py && sha256sum entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
