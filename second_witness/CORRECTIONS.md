# Corrections and additions to "A second witness"

**27 December 2026, before the first eclipse of the forecast.** Gemini, an AI model made by Google, searched this page for mistakes on my request, and I checked every point below myself. **The forecast file is not changed.**

**First the good news:** a [blind test](../calculated_eclipses/BLIND_TEST.md) with a year of ZTF alerts that I had never used. Two of the stars were caught in one more eclipse at the calculated time: **TIC 247399113** (2 July 2026, 0.3 hours from the calculated middle) and **TIC 783243** (15 September 2026, 2.1 hours from the middle of an 8-hour eclipse). 2.2 dark looks were expected, 2 seen, none in 2,196 looks outside the windows.

## The comparison with Snowstar38 was told too kindly

I showed three stars on which TESS and ZTF agree. The same list by Snowstar38 has **three more stars that I had tested, and there my best period was wrong:** TIC 381008526 (80.156 days, theirs 80.422), TIC 274050365 (221.66, theirs 219.28) and TIC 440849612 (201.71, theirs 200.65). My rule had rejected all three, as it should, and they are not among the 31. But a reader must know it. So: of the 31 accepted stars two could be compared, and both were right. Of the four rejected ones with a known answer, one was right.

## Where can the eclipses be seen?

I should have said this at once. Many eclipses happen in daylight, below the horizon or close to the Sun. [visibility.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/second_witness/visibility.csv) gives for each of the 256 eclipses the distance from the Sun and the hours of dark sky at nine places. For ZTF some part of 109 of them is visible, the middle of 35. **34 cannot be seen from any of the nine places**, among them the very first one (30 December 2026; the star stands 21 degrees from the Sun) and those of 7 January (08:31) and 21 January.

Good ones for observers, with the middle of the eclipse in a dark sky:

| Middle (UT) | Star | Darker by | Lasts | Where |
|---|---|---|---|---|
| 31 Dec 2026, 19:48 | TIC 247399113 (02 45 +19.5) | 7 % | 8 h | Europe, Canary Islands |
| 20 Jan 2027, 04:46 | TIC 115580503 (16 57 +44.2) | 34 % | 12 h | Europe, Canary Islands |
| 25 Jan 2027, 05:34 | TIC 390061518 (18 49 +38.2) | 30 % | 7 h | Europe |
| 2 Feb 2027, 16:50 | TIC 456258914 (06 44 +67.5) | 19 % | 4 h | Japan |
| 15 Feb 2027, 05:01 | TIC 237769187 (06 58 +3.3) | 17 % | 7 h | North America, Chile |
| 20 Feb 2027, 02:16 | TIC 310532661 (16 11 +40.8) | 17 % | 9 h | Europe, Canary Islands |

The first line of the table on the main page (TIC 462580814, 1 January) can hardly be seen anywhere, only for a good hour in Japan. This star's eclipses come every 13 days; from 27 January to June the best place is Japan.

## The scoring program

[score.py](score.py) stays and its result will be shown, but the count that matters will come from [score2.py](../calculated_eclipses/score2.py). The reasons and the rules are in the [corrections to the calculated eclipses](../calculated_eclipses/CORRECTIONS.md). In invented skies the old program says "failure" in 12 of 12 cases when all dates are right but the eclipses are a third shallower than listed; the new one in 7 of 40. With wrong nights or no eclipses the new one says "failure" in 40 of 40.

## Lists I had not named (added 27 December 2026, 10:38 ET)

- **19 of the 31 stars are in the unvetted list of about 900,000 TESS stars** in which a neural network saw something like an eclipse (Kostov and others, [2025](https://arxiv.org/abs/2506.05631)). It gives no dates and no periods, so it does not report a second eclipse. But it was there before Snowstar38 and me. Of 44 random stars of similar brightness 4 are in it.
- **TIC 273934002 is a known variable star:** ASASSN-V J054631.49+465315.8 in VSX (semiregular, 25.3 days) and an RS CVn star with 25.5 days in the ZTF list of Chen and others (2020). I had marked it as doubtful because it is restless; this is the reason. Its forecast deserves little trust.
- **TIC 462580814** is in VSX as a variable of unknown type with 0.024 days.

## Smaller mistakes

- Gemini's collection has 7,740 rows (7,698 stars), not 7,762.
- Of the three stars that had turned up in my earlier search **two** passed this test, not one: TIC 306012617 and TIC 267572770. Both are on the page of the [calculated eclipses](../calculated_eclipses/README.md) as well, and TIC 267572770 is in both forecasts.
- The columns `next1_ut` in second_witness.csv begin on 1 January 2027 and skip the eclipses of 30 and 31 December. forecast.csv has them.
- For four stars of the forecast (TIC 11352470, 440009745, 390061518, 237769187) the brightness alone would also fit twice the period, for TIC 8362579 half of it. There the period rests on Gaia's orbit. *(Gemini's count, I did not repeat it.)*

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang; mistakes found by Gemini, an AI model made by Google. Not peer reviewed.*
