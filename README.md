[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/oy-builds/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/oy-builds/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

# The World in One Page — Thursday, 3 December 2026

A one-page newspaper front page summing up the world news of Thursday,
3 December 2026. The lead story is India: the Lok Sabha passed the
Delimitation Bill with 363 votes, setting parliament at 850 seats with
a third reserved for women. Around it: Kim Jong Un meets Xi Jinping in
Beijing on his first state visit to China in 15 years, battery cars
take a record 34.3% of new UK car sales, Britain's drug watchdog backs
Wegovy for serious fatty liver disease, and the race for UN
Secretary-General stalls as Nusseibeh gains ground and Espinosa pulls
out. The footer briefs note the India–New Zealand Test drawn 0–0,
Putin meeting Pakistan's prime minister in Moscow, and 'slopaganda'
as Oxford's Word of the Year 2026.

The image (`entry.png`, 1024×1024) was drawn programmatically with
`draw.py` (Python + Pillow, DejaVu fonts, fixed layout, no randomness),
so it is pixel-exact and fully deterministic. `main.ts` (Node 22,
standard library only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output`), first checking it is a whole PNG within the 1 MiB
limit, then refusing to finish unless the copy is byte-for-byte
identical (size and sha256).

See `SOURCES.md` for the source of every pictured story.
