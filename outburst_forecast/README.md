# Forecast: which white dwarfs will flare up in the next weeks?

> **Note added 27 December 2026, 12:10 UT: this page has mistakes, see [CORRECTIONS.md](CORRECTIONS.md). Please use the corrected forecast, [issue 1b](ISSUE_1b.md), published before the window opened.** The text below is left as it was first published.

**Issue 1, made on 27 December 2026 at 03:30 UT, before the time it is about.** It covers 28 December 2026 00:00 UT to 27 January 2027 00:00 UT. The date of the commit on GitHub is the proof. These files will not be changed after that; results and corrections go into new files.

A dwarf nova is a pair of stars in which a white dwarf pulls gas from its neighbour. The gas collects in a disc, and every few weeks or months the disc tips over and the star becomes ten to a hundred times brighter for some days. Some do it like a slow clock, most are moody. Astronomers usually learn about an outburst when it is already running. **This is a list of 1,412 such stars with a chance for each: will it start an outburst in the next 14 days, in the next 30 days?** I found no earlier forecast of this kind for a whole sky survey (search of 26 December 2026).

**What it is good for.** Telescopes in space and big mirrors need hours to days of notice. To catch the first hours of an outburst, one has to watch the right star before it starts. The list says which ones.

![Test on the past](backtest.png)

## Does it work? The test on the past

I let the same program forecast 57 past dates (2022 to 2026), each time only with what could be known on that day, and compared with what happened (109,808 forecasts, 2,600 stars).

- **The odds hold.** Of the cases with "45 %", 46 % happened; of those with "75 %" (30 days), 76 %.
- **It is better than knowing how often each star flares on average.** The error (Brier score) is 6.8 % smaller for 14 days and 4.7 % smaller for 30 days. That is a small gain on average, but it was there in 45 of 49 past months for 14 days and in 52 of 53 for 30 days (months with enough clear nights). For the 24 steadiest stars it is 39 % (14 days).
- Every star was forecast by a model that had never seen that star. On the last 14 months, kept away from the model as well, the gain is a little smaller: 5.4 % and 3.1 %.

**A trap on the way.** My first test looked better, and it was wrong. The public alerts of ZTF contain a quiet night only if the star raises an alert within the next 30 days. I checked: of the quiet nights known for these stars, 99.8 % are known that way. So a star that stays quiet looks as if nobody had watched it. Whoever computes from alerts how often a star flares, gets too high a number. The cure is to take the list of all exposures of the telescope (IRSA) instead: 668,338 since 2018. That is what this forecast and its scoring use.

## The forecast

**[forecast_2026-12-27.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/outburst_forecast/forecast_2026-12-27.csv)**. The columns that matter: `p_14d` and `p_30d`, the chances; `rate_only_14d` and `rate_only_30d`, what the average rate alone would say (the opponent); `limit_mag`, how bright the new light must be to count.

If all goes as forecast, about **498 of the 1,412** stars start an outburst within 30 days. Because of weather and the Sun, ZTF will probably watch only 300 to 800 of them well enough to tell.

A few bright ones that amateurs can check:

| Star | Last outburst seen | Usual gap | 14 days | 30 days |
|---|---|---|---|---|
| CN Ori | 9 Dec 2026 | 19 days | 66 % | 92 % |
| X Leo | 15 Dec 2026 | 18 days | 70 % | 90 % |
| SV CMi | 24 Dec 2026 | 21 days | 31 % | 88 % |
| KT Per | 31 May 2026 | 14 days | 50 % | 82 % |
| GZ Cnc | 24 Dec 2026 | 18 days | 45 % | 80 % |

"Last outburst seen" means seen by ZTF. It may have missed one in between; the chances take that into account.

**With a date.** Only three stars are steady enough and were caught recently enough for a date. The range should hold in 8 of 10 cases:

| Star | Best guess | Range |
|---|---|---|
| CN Ori | 5 January 2027 | 29 December to 18 January |
| SV CMi | 14 January 2027 | 7 to 25 January |
| CSS 130223:051403+131707 | 27 January 2027 | 15 January to 13 February |

23 stars marked "candidate (this project)" are outbursting stars from my own search that are not in the variable-star index VSX (copy of October 2026). They are still being checked.

## Rules for the score, fixed now

1. **An outburst starts** at the first public ZTF alert (green or red) of new light brighter than `limit_mag`, after more than 10 days without any.
2. **A star counts** only if ZTF took public pictures of its field, deep enough, on at least 4 nights within 14 days (6 within 30) with no gap longer than half the window. Otherwise it is "not decided". The number of undecided ones will be given.
3. **The opponent** is `rate_only`. The measure is the Brier score (mean squared error of the chances).
4. **Success** means: over the first six monthly issues together, the forecast beats the opponent for 14 days and for 30 days, with the 95 % range of the 14-day gain above zero. **Failure** means it does not, and then I say so here. One issue alone is too small to decide; its result will be published anyway.
5. **For this issue alone** there is one hard test: the number of outbursts among the decided stars must be between 0.75 and 1.2 times the forecast number for 30 days (in 90 % of the past months it was between 0.81 and 1.14).
6. **The dates** succeed if at least 13 of the first 20 decided ranges hold.

The scoring program is already here: [score.py](score.py). ZTF's exposure list becomes public about 45 days later, so issue 1 can be scored from about 12 March 2027. Issue 2 is planned for the end of January.

## How the chance is made

For each star: the times of its past outbursts, the usual gap and its spread, how long ago the last one was, and on which nights since then the telescope would have seen one. From that 20,000 possible futures are drawn. A last step, learned from the 109,808 past cases, corrects the known weaknesses. Code: [code/outburst_forecast](../code/outburst_forecast).

**Weak points.** Alerts miss some outbursts (within a known outburst, 14 % of the nights with a picture have no alert). Superoutbursts are not treated apart. The limit is set 1.5 magnitudes below the usual top, so small outbursts do not count. Stars whose last outburst nobody saw get little more than their average rate.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed. Data: ZTF alerts through the ALeRCE broker, ZTF exposure list from IRSA, star names and types from the AAVSO Variable Star Index.*
