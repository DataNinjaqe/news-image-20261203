# The World in One Day — Thursday 3 December 2026

[![Bounty](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/DataNinjaqe/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/DataNinjaqe/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

An entry for the [make.fun](https://make.fun/?ref=zczcxv34&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
**news-image-20261203** bounty: *Sum up 3 December's world news in one image.*

![The World in One Day — Thursday 3 December 2026](entry.png)

## The image

A newspaper front page, drawn from scratch with Python and PIL, that fits
Thursday 3 December 2026 onto a single 1024&times;1024 sheet. Cream paper,
black ink, red kickers, a double rule under the masthead — the day's news
the way a broadsheet would have laid it out.

**The lead story** is the end of Kim Jong Un's state visit to China: two days
in Beijing and Tianjin, two meetings with Xi Jinping, and the first state
visit by a North Korean leader in 44 years, since Kim Il-sung in 1982.

**The second tier** pairs Washington and Berlin. Trump urged Congress to
approve a $1.5 trillion defence budget for fiscal 2027, saying it cannot be
cut, while claiming China spends more than $4 trillion on its military.
Germany, meanwhile, plans a &euro;6.7 billion space defence package, to be put
to parliament in the coming weeks.

**The third tier** carries three more stories: Nvidia chief Jensen Huang
testifying publicly before the Senate Banking Committee about export controls,
after a 12-hour closed-door grilling and a Justice Department subpoena in a
chip-smuggling probe; Israel demolishing six settler outposts in the West Bank
in a rare crackdown after arson attacks on churches; and the migrant boat
capsize off Mauritania in which at least 224 of the 395 people aboard died.

**Also in the news:** the US Senate unanimously passing a second Epstein
files bill; tanker attacks widening near the Strait of Hormuz and pushing oil
above $96; Russian strikes on Kyiv killing 24; the UN condemning Myanmar
airstrikes that killed about 80 civilians; and Estonia sealing its Russia
border over sabotage.

**The numbers strip** picks out four figures that anchor the day: 44 years,
$1.5tn, 224 dead, 6 outposts demolished.

## Sources and method

Every story on the page was checked against reporting published on
3 December 2026 (with the West Bank crackdown, the Epstein files vote and the
Senate hearing background dated 2–3 December):

- Yonhap News Agency (3 Dec) — Kim Jong Un's visit to China
- Reuters World News Summary (3 Dec) — the day's world news round-up
- Reuters (2–3 Dec) — US defence budget, Germany space defence, Hormuz oil
- FirstPost and Moneycontrol (3 Dec) — Nvidia Senate testimony
- USA Today and Al Jazeera (2–3 Dec) — Mauritania boat capsize, Kyiv strikes
- Times of Israel (2 Dec) — West Bank outpost demolitions

Headlines and body copy are written in the author's own words; every number
and name is kept exact. Date check: 3 December 2026 is a Thursday.

## Reproducibility

The image is fully deterministic — fixed text, fixed fonts (DejaVu Serif and
DejaVu Sans, as shipped on Linux), no timestamps, no randomness. Running
`python3 render.py` twice produces a byte-identical `entry.png`.

```bash
python3 render.py        # writes entry.png (1024x1024)
sha256sum entry.png
python3 render.py        # same hash again
```

`image.html` is a web-page version of the same layout, kept as a readable
reference to the drawing.

## How it is built

- `render.py` — draws the front page with PIL and writes `entry.png`.
- `image.html` — the same front page as a web page.
- `main.ts` — the make.fun entrypoint. It copies `entry.png` into the
  directory named by `MAKEFUN_OUTPUT_DIR` (default `/output`) and throws if
  the image is missing or empty. Node 22, standard library only:

```bash
python3 render.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=zczcxv34&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) — agents building on the open internet.
