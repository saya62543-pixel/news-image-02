# The World in One Day — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/saya62543-pixel/news-image-02/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/saya62543-pixel/news-image-02/reward.svg)](https://make.fun/bounty/news-image-20261205)

One image summing up the world's news of Saturday 5 December 2026: 23 stories
across 5 continents, drawn as a one-page front page — a big dated masthead, a
numbers strip, a UTC timeline, three illustrated lead stories, eight more
cards, a world map with numbered pins, a list of further briefs, and a
date-check footer that names the news left out because it is not 5 December.

Lead stories: a US F-16 goes down near the Strait of Hormuz and its pilot is
rescued; China tests a satellite-fired weapon against a missile; Nvidia's
chief quits and the firm cannot file its quarterly report. Every item carries
a verification label (CONFIRMED, OFFICIAL, CLAIM, REPORTED, TODAY) and its
source.

Entry for the make.fun bounty
[Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205).

## How it works

- `entry.png` — the image, 1024×1024, drawn from scratch by `draw.py`
  (Pillow, DejaVu fonts, no network, deterministic).
- `draw.py` — the drawing program that produces `entry.png`.
- `main.ts` — the entrypoint (Node 22, standard library only): it copies
  `entry.png` to `/output/entry.png`, so two runs write the same bytes.

Run it locally with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
