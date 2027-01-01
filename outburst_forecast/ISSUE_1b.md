# Forecast, issue 1b: the corrected one

**Made on 27 December 2026 at 13:00 UT, before the time it is about: 28 December 2026 00:00 UT to 27 January 2027 00:00 UT.** The date of the commit on GitHub is the proof. It replaces issue 1, which had [mistakes](CORRECTIONS.md). The files of issue 1 stay as they were, and both issues will be scored. Nothing here will be changed after the window opens; results and corrections go into new files.

A dwarf nova is a pair of stars in which a white dwarf pulls gas from its neighbour. Every few weeks or months the gas disc tips over, and the star becomes ten to a hundred times brighter for some days. **This is a list of 1,112 such stars with a chance for each: will it start an outburst in the next 14 days, in the next 30 days?**

![Test on the past](backtest_1b.png)

## What changed since issue 1

- **One star is one star.** All numbers under which the ZTF telescope lists the same star are now put together (294 of the 1,112 stars have more than one).
- **Only the past is used.** The brightness limit, the telescope fields and the list of outbursts are worked out anew for every past date, from data before that date. The same goes for the highest chance the forecast may give.
- **Stars and years drift.** In the last 14 months the first version of this repair promised about a tenth more outbursts than came. So the recipe now corrects itself with the windows of the last year that were already decided. The opponent gets the same correction.
- **22 objects were thrown out**: 15 because the variable-star index or a list of quasars says they are something else, 7 that I had set aside earlier after looking at them.
- **Stars the telescope cannot watch well in January were left out**, 1,179 of them, most of them because they stand near the Sun now. 301 more had too little data.
- **No dates any more.** Issue 1 gave three stars a date range. Tested on the past, my ranges held no more often than a random date of the same width. So they said nothing, and they are gone.

## The test on the past

I played the finished recipe through the past, every 30 days from 19 August 2022 to 27 September 2026. Each star's own record was used only up to that day, and every star was forecast by a model that had never seen it under any number. (The few general settings of the model come from the other stars, over all years. With those settings taken from earlier years only, and without the self-correction, the gain in the last 14 months is 7.1 % and 4.6 %, but too many outbursts are promised.)

| | 14 days | 30 days |
|---|---|---|
| forecasts | 35,860 | 43,341 |
| stars | 2,146 | 2,144 |
| error (Brier score) of the average rate | 0.1751 | 0.1903 |
| error of this forecast | 0.1636 | 0.1823 |
| **error smaller by** (95 % range) | **6.5 %** (5.7 to 7.2) | **4.2 %** (3.6 to 4.8) |
| better than the average rate at | 43 of 43 dates | 45 of 49 dates |
| the same, last 14 months only | 5.8 % smaller | 3.1 % smaller |
| outbursts seen / outbursts forecast, 90 % of the dates | 0.78 to 1.16 | 0.81 to 1.09 |

(Dates with fewer than 150 decided stars are left out of the last rows.)

**In plain words: the chances are honest, the gain is small.** Of the cases with "45 %" about 44 % happened, of those with "75 %" about 74 %. But the forecast beats "this star flares so and so often" only by a little. These stars are moody, and most of what can be known is how often each one flares.

## The forecast

**[forecast_2026-12-27b.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/outburst_forecast/forecast_2026-12-27b.csv)**. If all goes as forecast, about **249 of the 1,112** stars start an outburst within 14 days and about **409** within 30 days. ZTF will probably watch about 420 of them well enough for the 30-day score, and about 150 of those should flare up.

Some bright ones that amateurs can check:

| Star | Last outburst ZTF saw | Usual gap | 14 days | 30 days | 30 days, average rate only |
|---|---|---|---|---|---|
| ASASSN-15tc | 17 Dec 2026 | 23 days | 54 % | 78 % | 75 % |
| FO Per | 29 Jun 2026 | 23 days | 42 % | 78 % | 73 % |
| CN Ori | 24 Nov 2026 | 21 days | 56 % | 77 % | 72 % |
| SV CMi | 24 Dec 2026 | 22 days | 26 % | 77 % | 69 % |
| GZ Cnc | 24 Dec 2026 | 21 days | 44 % | 73 % | 68 % |
| CZ Ori | 21 Dec 2026 | 32 days | 36 % | 65 % | 69 % |
| VZ Pyx | 24 Dec 2026 | 42 days | 17 % | 51 % | 55 % |

The date is the beginning of that outburst. ZTF may have missed one in between; the chances take that into account.

| Column | Meaning |
|---|---|
| `ztf`, `other_numbers`, `name`, `type`, `ra`, `dec` | the star; type and name from the variable-star index VSX. "candidate (this project)": from my own search, still being checked (14 stars) |
| `window_start_mjd` | 61402 = 28 December 2026, 00:00 UT |
| `limit_mag` | how bright the new light must be to count (1.5 magnitudes below the star's usual top) |
| `ztf_fields` | the telescope fields used for the score |
| `last_outburst_seen`, `usual_gap_days`, `spread`, `gaps_used` | what the forecast rests on. Spread 0.2 is a steady star, 0.6 a moody one |
| `p_14d`, `p_30d` | **the forecast** |
| `rate_only_14d`, `rate_only_30d` | the opponent: what the average rate alone says |
| `chance_watched_14d`, `chance_watched_30d` | how often ZTF watched the star well enough at this time of year in the last five years |

## Rules for the score, fixed now

1. **An outburst starts** at the first public ZTF alert (green or red, under any number of the star) of new light brighter than `limit_mag`, more than 10 days after the last such alert, with at least one night in between on which a deep picture shows nothing of the kind.
2. **A star counts** only if ZTF took public pictures of its field, deep enough, on at least 4 nights within the 14 days (6 within the 30), with no gap longer than half the window. Otherwise it is "not decided". The number of undecided ones will be given.
3. **The opponent** is `rate_only`. The measure is the Brier score, the mean squared error of the chances.
4. **Success** is as in issue 1: over the first six monthly issues together, the forecast beats the opponent for 14 days and for 30 days, with the 95 % range of the 14-day gain above zero. Issue 1b takes the place of issue 1 in this count, and the result with issue 1 instead will be shown next to it.
5. **For this issue alone** the hard test is also the same: the number of outbursts among the decided stars must be between 0.75 and 1.2 times the forecast number for 30 days.
6. The rule about dates falls away, because there are none.

The scoring program is [score_b.py](score_b.py). I tried it on a past date (29 July 2026, 1,770 stars): it gave the same 3,540 answers as the test above, and freshly loaded alerts of 40 stars were the same as mine. ZTF's list of pictures becomes public about 61 days after each night, so the score can be made from about 30 March 2027.

## Weak points

- **The list of stars was made with today's knowledge.** A star is in it because somebody noticed its outbursts, some of them during the test years. That can make the past look a little easier than the future.
- At the last two test dates (28 August and 27 September 2026) only 0.7 to 0.9 of the expected outbursts came. If that goes on, rule 5 can fail.
- Alerts miss some outbursts, and a star with a long gap in its record gets little more than its average rate.
- Superoutbursts are not treated apart.
- The recipe was repaired after I had seen the first test. The stars and dates were kept apart in the test, but I made the choices knowing the past. Only the coming months are a clean test.

Code: [code/outburst_forecast/v2](../code/outburst_forecast/v2).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed. Data: ZTF alerts through the ALeRCE broker, ZTF exposure list from IRSA, star names and types from the AAVSO Variable Star Index, quasars from Milliquas.*
