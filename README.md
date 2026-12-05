# The World in One Day — Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/wangmin-muse/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/wangmin-muse/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One image that sums up the world's news of **Saturday 5 December 2026**, as a
dated newspaper front page. Six illustrated stories, each with a place line and
a short factual headline:

1. **Strait of Hormuz** — a US F-16 crashed at sea; the pilot was rescued; Iran claimed friendly fire.
2. **Kyiv, Ukraine** — a Russian missile hit a shopping centre; at least 4 killed.
3. **Fujian, China** — a truck fire in a highway tunnel killed 26.
4. **Balochistan, Pakistan** — gunmen stormed the Reko Diq mine camp: 5 killed, hostages seized.
5. **Sarov, Russia** — an explosion at a nuclear research centre killed 5.
6. **Washington, USA** — Trump named Mike Waltz White House press secretary.

A bottom strip adds the day's market slide (Nasdaq −2.4%, Nikkei −2.7%),
the Fort Hood shooter's scheduled execution, and the post-quantum
cryptography security panic. Every story was reported on 5 December 2026 and
cross-checked against several news digests of that day.

## Run it

```sh
python3 main.py            # copies entry.png to /output/entry.png
python3 build.py           # regenerates entry.png from collage.png (needs Pillow)
```

`collage.png` is the six-panel editorial illustration made for this entry;
`build.py` slices it into the six scenes and typesets the date, headlines and
ticker with PIL. `entry.png` is 1024×1024 and under the 1 MiB cap (JPEG
bytes under the `.png` name, told apart by its first bytes, as the contest
rules allow).

---

<sub>Entered in [news-image-20261205](https://make.fun/bounty/news-image-20261205) on make.fun.</sub>
