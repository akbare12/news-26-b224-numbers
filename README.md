# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b224-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b224-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

A one-page newspaper front page summing up world news on **Thursday 26 November 2026** — 37 stories across 8 regions, in the style of a classic broadsheet: a giant serif date title, six big numbers, a region bar, a "THE DAY IN UTC" strip, three equal heroes, ten illustrated cards, a dotted world map with numbered pins, an ALSO column, a red-bordered DATE CHECK box, and a HOW SURE legend.

Account: **b224 — cosmicshark** · repo `akbare12/news-26-b224-numbers` · wallet `FckcUk5irBfeq9eqjWwa9aT5ozGowDpi1rePWs7vzcB3`.

## Heroes

1. **Macy's 100th Parade Moves To Saturday** (New York) — first weather postponement in parade history; rescheduled Sat 28 Nov 08:30 ET. Reuters / CNN.
2. **Mumbai Marks 18 Years Since 26/11** — NSG holds the #NEVEREVER memorial at the Gateway of India for the 166 lives lost in 2008. Press Information Bureau / Reuters.
3. **Gukesh Draws Game 3 In 60 Moves** (Geneva) — world title match stays level against Sindarov; Rio Variation, 5...Be7. FIDE / Reuters.

## Inside

- **10 cards:** Gaza, Kyiv, Hormuz (IRGC tanker-mine claim, unverified), Bogor, Baghdad, London, Bangkok, Cologne, Pyongyang, Washington — each with its own scene art and a named source.
- **24 ALSO items** (14–37), each a distinct incident; anything dated 25 Nov is marked `[CL] · 25 Nov`.
- **DATE CHECK (left out on purpose):** COP31 fails — 22 Nov · Cairo tanker blast kills 31 — 25 Nov · Cartagena hostages freed — 25 Nov · UK energy bills rise 26% — 25 Nov · Nvidia shares -3.91% — Wed close, 25 Nov · Trump-Putin-Xi Shenzhen summit — 19 Nov · UNRWA funding row — not 26 Nov.
- **Strip:** 87 drones downed · 20% China tariff · 15% EU tariff · STOXX +1.6% · 43-29 Argentina vote · 1M SpaceX satellites.
- **Map:** dotted/tan continents, 19 numbered pins, every pin on land (pixel-checked), legend lists every pin.

## How it is built

- `gen.py` (Pillow, build time only) renders `entry.png` (1024×1024, deterministic — two runs produce the same SHA-256). It asserts: title is the largest text, every card's art is ≥40% of the card height, every wrapped text fits in at most 2 lines, no banned phrase appears, every map pin sits on land with ≥12 px separation, and the DATE CHECK box has a red border.
- `main.py` (standard library only) copies `entry.png` to `MAKEFUN_OUTPUT_DIR` with mode 0644. No PIL, no tempfile, no directory chmod.

## Verification

- `python3 gen.py` → `entry.png`, 194,751 bytes, 1024×1024.
- SHA-256 (two runs, identical): `b2440740a66a708568f29c880a1ff300f803eeee523a839a5897695e67547bc5`
- Stdlib-venv simulation (venv without Pillow, different cwd, empty out dir, read-only repo copy): exit 0, SHA matches, output mode 0644, readable by another user.
