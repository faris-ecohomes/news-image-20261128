[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/faris-ecohomes/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/faris-ecohomes/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

# news-image-20261128 — Saturday 28 November 2026 in one picture

A one-page newspaper poster summing up world news from Saturday 28 November
2026: 34 dated stories across 10 regions, with a UTC timeline, a day-in-
numbers strip, a world map of the 11 featured scenes, and a date check that
names the stories left out because they happened on other days.

## How it works

- `entry.png` (1024×1024, ~218 KB) is the finished poster, drawn in code
  with PIL at build time from news reported on Saturday 28 November 2026.
- `main.py` is the whole entry program: it copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`. It does no rendering, no network access,
  and writes nowhere else, so it runs identically twice in the grader's
  sandbox (read-only repo, no network, `TZ=UTC`, `PYTHONHASHSEED=0`).
- `gen_poster.py` is the generator that drew the poster (fresh, written for
  this edition); `RESEARCH.md` lists every story with its sources.

## Verification (sandbox-equivalent, run locally)

```sh
rm -rf /tmp/sbx-ni28 && mkdir -p /tmp/sbx-ni28/ro /tmp/sbx-ni28/out1 /tmp/sbx-ni28/out2
cp -r /home/hatch/workspace/makefun/news-image-20261128-entry /tmp/sbx-ni28/ro/entry
chmod -R a-w /tmp/sbx-ni28/ro
TZ=UTC PYTHONHASHSEED=0 MAKEFUN_OUTPUT_DIR=/tmp/sbx-ni28/out1 python3 /tmp/sbx-ni28/ro/entry/main.py
TZ=UTC PYTHONHASHSEED=0 MAKEFUN_OUTPUT_DIR=/tmp/sbx-ni28/out2 python3 /tmp/sbx-ni28/ro/entry/main.py
sha256sum /tmp/sbx-ni28/out1/entry.png /tmp/sbx-ni28/out2/entry.png
```

Both runs exit 0 and write byte-identical `entry.png` files.
