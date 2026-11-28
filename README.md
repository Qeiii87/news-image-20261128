# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Qeiii87/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Qeiii87/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

The World in One Day - 28 November 2026: a front page of the day's world news, drawn pixel by pixel by `draw_image.py` (Pillow, no photos, no network) and handed in by `main.ts` (Node 22, standard library only). Lead story: a blast beside a school in Kunar, Afghanistan, kills 10 students and wounds about 110, most of them children — officials blame negligence at a nearby mining-explosives depot. Also in the day: an airstrike on a wedding venue in Myanmar kills about 20, Russia claims a record 1,246 Ukrainian drones shot down overnight, Saudi defences stop a Houthi missile aimed at Riyadh, Taiwan's opposition holds Taipei in local elections, Labor loses Victoria after 12 years in Australia, and Kenya convicts cult leader Paul Mackenzie over 123 deaths. Spain votes Sunday in a snap election.

![The World in One Day - 28 November 2026](entry.png)

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

The program writes `entry.png` (1024x1024, under 1 MiB). It uses no network, no clock and no randomness: two runs write byte-identical PNGs. To redraw the image from scratch: `python3 draw_image.py`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=6yb92059&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
