# The World on One Day — Friday 4 December 2026

One image that sums up the world's news of Friday 4 December 2026:
42 stories on a single newspaper front page, 1024×1024.

## What the image shows

- **Masthead:** "THE WORLD ON ONE DAY" with the date, Friday 4 December
  2026, and the count — 42 stories, 15 drawn, 27 in brief, all times UTC.
- **Friday in numbers:** 62 dead in Papua, −6,000 US jobs, 6.0% RBI repo
  rate, $42k Bitcoin, 500 troops for Gaza, 14m hit by the Woolworths
  cyberattack.
- **Friday in UTC timeline:** 04:30 RBI · 07:22 Papua · 13:30 US jobs ·
  18:05 Bitcoin · 20:49 Gaza.
- **15 lead stories** with drawn illustrations, each tagged CONFIRMED,
  OFFICIAL or REPORTED, with a WHY IT MATTERS note on the three biggest:
  Kyiv struck again (2 killed), Bitcoin's crash to $42,000 (−14%),
  Papua riots (62 dead), US jobs (−6,000), RBI rate hike (+50bp to 6%),
  Bolton sentenced (6 months), the F-16 pilot rescued at sea, Duterte
  testifying at her trial, Kim Jong Un returning from China, the
  500-strong Gaza force, Yoon's sentence cut to 23 years, Hezbollah
  clashes in Beirut, the Woolworths attack (14 million), Estonia's
  Baltic warning, and PNG rejecting the Bougainville vote (81–25).
- **Also on Friday 4 December:** 27 further stories in three columns.
- **Where it happened:** a world map with numbered pins for the 15 lead
  stories and dots for the rest; coastlines from Natural Earth data.
- **Date check bar** and a "how sure" legend (OFFICIAL / REPORTED /
  CLAIM) plus a sources footer.

All illustrations are drawn for this page — no photographs, no faces,
no victims, no blood, no real logos.

## How it runs

```sh
python3 main.py
```

`main.py` (Python standard library only) copies `entry.png` into the
directory named by `MAKEFUN_OUTPUT_DIR`, or into a folder outside the
repository when that variable is not set, and exits 0. It never writes
inside the repository.

## Sources

Stories were taken from two dated sources for 4 December 2026 only:
a 26-story hard-news file and a 16-story fresh-research file. Stories
first published on another day were left out — the Sarov blast of
3 December evening, for example, is not in the image. Bitcoin uses the
full day's verified figures (first break below $50,000 since August
2024, evening around $47,450, flush to about $42,000 late in the day,
close near $45,358, down about 14%).

## License

MIT — see `LICENSE`.
