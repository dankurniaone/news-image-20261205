# The World in One Day — Saturday 5 December 2026

One image that sums up the world's news of Saturday 5 December 2026, built for the make.fun news-image bounty: 48 dated stories across 10 regions, every story tagged with its verification status, a big-number strip, a UTC timeline of the day, and a written date check.

[Bounty page](https://make.fun/bounty/news-image-20261205)

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/dankurniaone/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/dankurniaone/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

## How it works

`main.py` (Python 3.13, standard library only) copies the rendered broadsheet `assets/entry.png` to the output directory as `entry.png`. No network, no randomness: the same bytes every run.

## The image

A broadsheet front page for 5 December 2026. The masthead names the day, the number strip leads with the day's figures (RBI rate 6%, Bitcoin under $50,000, 25 killed in Russian strikes on Ukraine, the UN's $2.8bn Horn of Africa appeal, 40C heat in Australia, four cheetah cubs at Kuno), and 48 stories run in three columns, each with a region tag and a status tag: CONFIRMED, OFFICIAL, REPORTED or CLAIM, with a legend at the foot. A UTC timeline strip marks the day's key times, from Bitcoin sliding under $50,000 at 00:14 UTC to the SpaceX NROL-132 launch window at 19:48 UTC. A date check box lists what was left out and why.

The three featured photos are real, freely licensed file photos, captioned as such: a Falcon 9 on the pad at Vandenberg (NASA/Bill Ingalls), a world championship chess game in play (Eteri Kublashvili, 2023 championship), and flooded tents in Deir el-Balah (Ashraf Amra/UNRWA, 2025).

## Build

The broadsheet was drawn in this session with a Pillow render script kept outside the repo (`../news-image-20261205-build/render.py`). The program itself only copies the finished image, so the graded run is deterministic.

## Sources

AP, Al Jazeera, The Hindu, USA Today, The West Australian, Wall Street Journal, UN OCHA, Reserve Bank of India, SpaceX. Every story was checked against a primary report and dated to 5 December 2026; anything from an earlier date is listed in the image's date check box.
