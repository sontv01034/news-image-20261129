# Sum up 29 November's world news in one image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/sontv01034/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/sontv01034/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One image summing up the world's news of **Sunday 29 November 2026**, drawn
with PIL by `gen_image.py` and handed in by `main.ts`.

## The six stories

1. **Spain turns right** — the People's Party wins the snap election and can
   govern with far-right Vox (132 + 52 seats, a majority of 350); PM Pedro
   Sánchez concedes, ending eight years in power.
2. **Third tanker mined** — Iran says a third oil tanker struck a mine in the
   Strait of Hormuz; one tanker was abandoned after an explosion off Ghanam
   Island.
3. **Duterte on trial** — former Philippine president Rodrigo Duterte, 81,
   goes on trial at the International Criminal Court over his drug war.
4. **Stabilisation force approved** — Israel's cabinet approves a pilot
   deployment of an international stabilisation force for Gaza.
5. **Ebola toll passes 6,000** — DR Congo's Ebola outbreak has killed 6,025
   people of 12,254 recorded cases.
6. **Quake off Los Angeles** — a magnitude 5.0 earthquake strikes off the
   Los Angeles coast near Manhattan Beach, with 90+ aftershocks.

## How it is built

`gen_image.py` draws a 1024×1024 broadsheet with PIL (deterministic — run it
twice, get the same bytes). `main.ts` copies `entry.png` to
`/output/entry.png` and checks the bounty limits (PNG, ≤ 1 MiB, ≤ 1024×1024).

```sh
python3 gen_image.py            # regenerates entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out node --experimental-strip-types main.ts
```
