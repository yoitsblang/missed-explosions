# A second witness: 31 stars that were seen in eclipse only once

> **Part 2 (27 December 2026):** [63 more stars, seen again by ASAS-SN](../second_witness_2/README.md), and old eclipses on glass plates.
>
> **Added 27 December 2026.** (1) A [blind test](../calculated_eclipses/BLIND_TEST.md) with a year of data I had never used: two of the stars were caught in one more eclipse at the calculated time. (2) Mistakes on this page, a better scoring program, and where on Earth each eclipse can be seen: [CORRECTIONS.md](CORRECTIONS.md). The text below is left as it was first published.

Many stars are pairs that circle each other. If we see the orbit from the side, one star covers the other once per round and the light drops for some hours. If a round takes months, the drop is easily missed, and **one** drop proves little: it could be a fault or a chance event. Only a second one, on the right date, makes it a clock.

Snowstar38 (GitHub, [Eclipses by Appointment](https://github.com/Snowstar38/eclipses-by-appointment)) has calculated such dates from the star wobbles in the new Gaia data, looked at them with the TESS satellite and accepted 5,228 stars. **256 more stars showed one convincing eclipse and were left out of the count until it repeats**, and 76 were put on hold. TESS watches a place for about a month and leaves again, so for slow pairs the second eclipse may take years.

Another telescope was watching all the time: ZTF in California has taken pictures of the northern sky every few nights since 2018. So I looked there.

![The 31 stars](second_witness.png)

*Grey: the one eclipse that TESS saw. Dots: single ZTF pictures from other years, laid on top with the new period.*

## What came out

| | Tested | Dark again in ZTF | Expected by pure luck |
|---|---|---|---|
| One eclipse, "not counted" | 82 | **26** | 0.8 |
| On hold | 23 | **5** | 0.1 |

"By pure luck" was measured, not guessed: the same test with 40 wrong dates for every star.

**A blind test came for free.** Snowstar38's team has meanwhile found repeats of some of these stars in later TESS data. I saw that list only after my own result was finished. Three stars are on both:

| Star | Period from TESS | Period from ZTF |
|---|---|---|
| TIC 267572770 | 200.4922 days | 200.493 ± 0.007 |
| TIC 310532661 | 176.3543 days | 176.354 ± 0.002 |
| TIC 71387942 (my rule had *not* accepted it) | 40.3245 days | 40.3235 |

For the other 29 stars I found no earlier report of a second eclipse (Snowstar38's files, VSX, and Gemini's collection of 7,762 stars named in recent Gaia DR4 works, 27 December 2026). That is no proof that nobody has it.

**Whose find is it?** The stars are Snowstar38's finds. New here are only the second eclipse, from a different telescope, and the better period.

## How sure is each star?

- The clearest are TIC 462580814 (dark in 18 nights), 405541872 (7 nights), 115580503, 783243, 376606601 and 11352470.
- Eleven stars rest on a single dark night in ZTF: column `ztf_nights_dark` in [second_witness.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/second_witness/second_witness.csv). The column `best_wrong_date_score` shows how well the best wrong date did. If it is close to `score`, be careful (TIC 427818512, 230668688, 237769187).
- **Two passed the rule, but I do not trust them by eye:** TIC 273934002 is a restless star, and TIC 99233805 has dark points outside the eclipse too.
- Six have a second possible period (column `second_solution`).
- For the other 74 tested stars ZTF decides nothing. It never had enough good nights at every date that Gaia's period allows, so I cannot say of a single one that the eclipse did *not* repeat.
- ZTF pictures are sharp to about 2 arcseconds, those of TESS to about 21. So where the dip shows up in ZTF, it belongs to this star or to one very close to it.

## The next eclipses, fixed now

[forecast.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/second_witness/forecast.csv) lists 256 eclipses of 23 stars from 30 December 2026 to the end of 2028. **It was made on 27 December 2026; the date of the commit is the proof. It will not be changed.** Corrections and results go into new files. Left out are the two doubtful stars, the other five with a second possible period, and TIC 230668688: it has three stars, and there the clock can wander.

Some of the first ones that are deep and well timed (times are UT for the Earth, middle of the eclipse):

| Date (UT) | Star | Position | Brightness G | Darker by | Lasts | Error of the time |
|---|---|---|---|---|---|---|
| 1 Jan 2027, 22:08 | TIC 462580814 | 15 32 +30.6 | 12.8 | 13 % | 5 h | 0.3 h |
| 7 Jan 2027, 09:04 | TIC 26270033 | 14 52 -9.4 | 13.7 | 25 % | 11 h | 0.7 h |
| 20 Jan 2027, 04:46 | TIC 115580503 | 16 57 +44.2 | 14.1 | 34 % | 12 h | 0.8 h |
| 25 Jan 2027, 05:34 | TIC 390061518 | 18 49 +38.2 | 14.1 | 30 % | 7 h | 0.4 h |
| 2 Feb 2027, 16:50 | TIC 456258914 | 06 44 +67.5 | 13.0 | 19 % | 4 h | 0.3 h |
| 20 Feb 2027, 02:16 | TIC 310532661 | 16 11 +40.8 | 13.5 | 17 % | 9 h | 0.8 h |
| 16 Mar 2027, 09:53 | TIC 10153707 | 11 41 +39.4 | 13.4 | 24 % | 9 h | 0.7 h |

If you watch one, a picture where nothing happens is worth as much as one with the eclipse.

**Rules for the score.** *Hit:* inside the window (two errors plus half an eclipse on each side) the star is darker by at least half of the listed depth. *Miss:* the window was watched without a gap longer than half of the eclipse, and that did not happen. *Open:* everything else. One good night is enough for a hit but a miss needs many, so this count alone would flatter me. Therefore every look near a date counts, whatever it shows: the forecast gives each look a chance that the star is dark, the number of dark looks must lie in the 95 % range that follows from it, and the squared error must beat an opponent who only knows how much of its time the star spends in eclipse. **Success** means both, over all looks until the end of 2028. The program is here: [score.py](score.py).

## How it was done

The rules were written down before the test ([rules.md](rules.md)). For each star the middle, length and depth of the TESS eclipse were taken as given. Then all periods within three errors of Gaia's period were tried on the single ZTF pictures, and the best fit was compared with the best fit for 40 wrong dates. 117 stars fit the limits (declination over -28, G 12.5 to 18, at least 3 % deep); 12 of them had too few ZTF nights or no usable data. For 22 stars I had the ZTF data already from an earlier search of my own, and three had turned up there; of these three only TIC 306012617 passed this stricter test. ZTF times were moved from the Sun-based to the TESS clock. Code: [code/second_witness](../code/second_witness).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang; Gemini, an AI model made by Google, collected the lists of earlier finds. Not peer reviewed. Data: Snowstar38 (Eclipses by Appointment, state of 27 December 2026, 06:38 UT), ESA/Gaia/DPAC (Gaia DR4), ZTF data release 24 through the SNAD service, NASA TESS, AAVSO Variable Star Index.*
