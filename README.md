# The World in One Day — Friday 27 November 2026

A one-page broadsheet summing up the world's news of Friday 27 November 2026:
**40 dated stories, 10 regions, 13 drawn scenes, a world map with pins, a UTC
timeline and a date check.**

Lead stories: Russia fires 155 drones at Ukraine overnight (6 killed, 25 hurt)
as Zelenskyy warns of a new mass strike; the EU summit ends early with no deal
on the budget or the €45bn Ukraine loan; Beijing's "national team" lifts China
stocks — STAR 50 +15%, its best day in two years.

Date discipline: every story is an event of, or first reported on, 27 November
2026. The Kuwait drone strike, the Cairo tanker fire and the Senegal AFCON
ruling are deliberately NOT in this edition — they belong to earlier days.

## How it is built

`make_image.py` draws the whole front page with Pillow (DejaVu Sans) — masthead,
lead strip with a drawn night scene over Kyiv, ten region blocks, an "also on
the day" strip, a schematic world map, a UTC timeline and a footer with the
story count and sources. It asserts the story count is exactly 40 and fails
loudly on any block overflow.

`main.ts` (Node 22, standard library only) validates `entry.png` — PNG magic,
≤1 MiB, ≤1024×1024 — then copies it to the output directory.

## Verify

```sh
python3 make_image.py        # regenerates entry.png (40 stories)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Sources: Reuters, AP, Al Jazeera, BBC, MarketWatch, OkayAfrica, Africa Center.
Checked 28 November 2026.
