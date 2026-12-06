# One Day in the News — Sunday, 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/giandraharfan11-crypto/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/giandraharfan11-crypto/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

Entry for the [make.fun news-image-20261206 bounty](https://make.fun/bounty/news-image-20261206).

A single image that sums up the world news of Sunday, 6 December 2026,
for the make.fun `news-image-20261206` competition. The image is a
newspaper-style front page: a masthead with the date, one lead story and
four more stories from four regions.

## The stories

1. **United States — Fort Hood execution (lead).** Former US Army Major
   Nidal Hasan was executed by a 14-member volunteer firing squad at
   Fort Hood, Texas, and pronounced dead at 1:17 p.m. CST. Hasan killed
   13 people in the 2009 Fort Hood shooting. It was the first US
   military execution in 65 years and the first by firing squad since
   the Second World War.
2. **Pakistan — Reko Diq mine attack.** Militants stormed the Barrick
   copper-gold mining camp at Reko Diq in Balochistan. Eight hostages
   were killed — one Australian, two South Africans and five
   Pakistanis — and all seven gunmen were killed by security forces.
   The Balochistan Liberation Front claimed responsibility.
3. **China — Fujian tunnel fire.** A truck caught fire in the Jikeng
   Tunnel on the Shenyang–Haikou Expressway in Fujian province, trapping
   a bus behind it. Thick smoke killed 26 people.
4. **Middle East — Saudi–Houthi escalation.** The Saudi-led coalition
   intercepted Houthi missiles and drones aimed at the Riyadh region and
   a Red Sea port, then launched what it called a "decisive military
   response" against the Houthis, who threatened sites in Riyadh.
5. **Ukraine war — MI6 casualty estimate.** MI6 chief Blaise Metreweli,
   speaking at the Doha Forum, said more than 600,000 Russian troops
   have been killed in Ukraine since the 2022 invasion, with total
   Russian casualties above 1.6 million.

Every story above was reported on 6 December 2026 (events of 5–6
December, first reported on 6 December in Asia-Pacific time zones).
The image states no fact beyond what those reports said: casualty
figures are the ones reported, and the Houthi threats are reported as
threats, not as strikes that happened.

Sources: Associated Press, Reuters, NPR, CCTV / Xinhua, Saudi Press
Agency, MI6 (Doha Forum).

## How the program works

`main.py` is a plain Python 3.13 program using only the standard
library. It copies `entry.png` — the image that ships in this
repository — into the output directory given by the
`MAKEFUN_OUTPUT_DIR` environment variable (default `/output`). It
makes no network access and reads nothing outside the repository.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png
```

The image itself was drawn from scratch with a small raster-drawing
script (rectangles, circles, triangles and a hand-built 5x7 bitmap
font); no photograph or third-party artwork is used.

## License

MIT — see `LICENSE`.
