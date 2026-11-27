# The World in One Day — Friday 27 November 2026

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261127)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Entry for make.fun's **"Sum up 27 November's world news in one image"**
($100, top 50 share the prize). `main.py` draws a 1024×1024 broadsheet
PNG with PIL — no network, fully deterministic:

- Masthead + red lead banner (Kuwait drone attack)
- KPI strip: Brent $96.57, Ebola 12,000+, NZ 65/130, UK migration 77K
- **40 dated stories in 10 regions**, corroborated stories tagged "2 SRC"
- 4 drawn scenes, a schematic numbered world map, a UTC daypart timeline
- A date check: every story happened or was first reported on 27 Nov 2026

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

Winner-pattern research that shaped this entry is in
[`news-image-strategy.md`](../news-image-strategy.md) (local notes, not
part of the graded program): 40–59 dated stories beat 16–21, 10 regions,
timeline + map + date check, concrete numbers, credibility tags.
