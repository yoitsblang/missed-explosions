# Corrections and additions to the calculated eclipses

**27 December 2026, before the first eclipse of the forecast.** Gemini, an AI model made by Google, searched this page for mistakes on my request, and I checked every point below myself. **The forecast file is not changed.** No star is taken out.

**First the good news:** a [blind test](BLIND_TEST.md) with a year of alerts that I had never used. The dates hold: 13 dark looks, 13.6 calculated.

## The scoring program

[score.py](score.py) stays as it is and its result will be shown. But the count that matters will come from **[score2.py](score2.py)**, for these reasons:

1. The old one joins all pictures within 3.6 hours to one look. In a long series by an amateur, a short eclipse gets lost in it.
2. It pretends that pictures have no noise and that length, depth and shape of an eclipse are known exactly. I tried it on invented skies: when all dates are right but the eclipses are a third shallower than listed, it says "failure" in 10 of 12 cases. The new one says "success" in 36 of 40, and still "failure" in 40 of 40 when the nights are wrong or there is no eclipse.
3. It can hardly ever say "miss", because the Sun rises in between. The new one says "miss" when no look is dark although at least one should have been in 95 % of the invented skies.

The rules are written at the top of the program. Its limits: if all errors of the dates were four times larger than I say, it would notice that in only 29 of 40 skies. 

**Where the pictures come from, and when.** "First score in about March 2027" was wrong for the data I had used: ZTF's measured brightnesses are published more than a year late. But ZTF sends alerts of missing light within a day, and its list of pictures is public after about 61 days. [make_observations.py](make_observations.py) turns both into a table for the scoring program. So hits can be seen the next day, and the first numbers are possible in April 2027. A verdict needs 20 eclipses that somebody looked at. ZTF alone will probably reach that in the second half of 2027.

## Where on Earth can an eclipse be seen?

I should have said this at once. Many eclipses happen in daylight or below the horizon for ZTF. [visibility.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/calculated_eclipses/visibility.csv) gives for each of the 302 eclipses the hours of dark sky (star higher than 25 degrees, Sun lower than -12) at nine places from Hawaii to Australia. At ZTF's place some part of 202 of them is visible, the middle of 60. Nine cannot be seen from any of the nine places. Of the table "The next ones" on the main page: 12 January, 01:43 is for Europe; 12 January, 04:38 and 18 January for North America; 4 February for Europe and the eastern USA; 20 January and 10 February (13:24) can be seen only in part, best from Japan.

## Two eclipses that were left out

The forecast begins on 1 January 2027, so it skipped two eclipses in the last days of 2026. They are in [forecast_addition_2026-12-27.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/calculated_eclipses/forecast_addition_2026-12-27.csv), made with the same program:

| Middle (UT) | Star (Gaia DR4) | G | Darker by | How long | Error | Where |
|---|---|---|---|---|---|---|
| 30 Dec 2026, 20:15 | 2198011021974583040 (22:06:48, +56:10:03) | 13.5 | 11 % | 10 h | 1.2 h | Europe |
| 31 Dec 2026, 23:36 | 421096911742904704 (00:29:26, +54:39:48) | 13.1 | 5 % (green), 8 % (red) | 12 h | 0.9 h | Europe, eastern USA |

## Facts that were wrong

- **KIC 6422170 (2104506319750392576) was known.** It is in the Kepler catalogue of eclipsing pairs (Kirk and others 2016, period 624.312 days; here 624.321). I had only seen its entry in VSX.
- **510272901092460416** has no entry in VSX. The one I gave belongs to a neighbour 7.5 arcseconds away.
- **2971999106910486144** and **1634945894691822208** are in VSX as rotating stars (the second is Snowstar38's find anyway). I had not looked up 13 of the 90 stars there; now all are done.
- So the count is: 29 stars reported before as eclipsing, 3 in VSX as something else, and still 58 for which I found no earlier report. *(Later the same day: 47, see the next section.)*
- **Grades:** 50 stars have grade A, 35 B and 5 C, not 48 and 37.
- **"Gaia's dates are honest"** was too kind. I had made Gaia's errors 1.25 times larger beforehand and did not say so. Without that the spread is 1.4 times the error, so Gaia's errors are about 40 % too small for these dates. Also, only stars near Gaia's date could be found at all, so the real spread may be larger still.
- **The control group:** at tilts of 70 to 80 degrees an eclipse is very unlikely, not impossible (a giant star on a very stretched orbit could still be touched). None was seen.
- **"0.6 such stars by wrong dates"** counts passages, not stars, and I had chosen the stricter rule after seeing the first result. Take it as "about one".
- The positions are for the middle of 2017, not 2016.
- **Two stars are on both pages:** TIC 267572770 (2133995737002385024; in both forecasts) and TIC 306012617 (1746995441051126528).
- Five stars have two kinds of eclipse, each with its own fitted period. The two periods agree within their errors but should be one and the same.

## A list I had not asked (added 27 December 2026, 10:38 ET)

Kostov and others ([2025, TESS Ten Thousand Catalog](https://arxiv.org/abs/2506.05631)) published, besides 10,001 checked eclipsing pairs, a list of about 900,000 stars in which a neural network saw something like an eclipse in the TESS data. They call it unvetted; it gives no dates and no periods. None of my stars is among the 10,001. But **30 of my 90 stars are in the long list, and for 11 of them I had written that I found no earlier report.** That sentence was wrong for them.

What does the list mean? I asked it for 44 other stars of the same brightness, half a degree away: 4 are in it, 9 %. Of mine it is 33 %. So for most of these stars the network probably did notice an eclipse in TESS. What it does not have is the date of the next one. The 11 stars, with their TESS numbers:

1305071584358298112 (TIC 219747128), 1664028870598967424 (TIC 142413710), 1928636857906030080 (TIC 346337838), 2007978785210583680 (TIC 415741147), 2009653959883451392 (TIC 427164030), 2059362777514523520 (TIC 87675065), 2084097562880779648 (TIC 416966938), 2169984676734118272 (TIC 365214925), 383736571777485312 (TIC 440049306), 4569302941851898880 (TIC 43330575), 918795969651067136 (TIC 39021156).

**The count is now:** 29 stars reported before as eclipsing, 3 in VSX as something else, 11 in this unvetted list only, and 47 for which I found no earlier report.

**How I missed it, and a fault in my check.** I had not asked this list for these stars at all. And when I did, I found that the catalogue server (the VizieR copy at Harvard) sometimes sends an empty answer because its database is down, and my program [vsx.py](../code/calculated_eclipses/vsx.py) took that for "not listed". So I asked again for all 90 stars, in VSX (two servers), Kostov's two tables, the ZTF list of Chen and others (2020) and Gaia's list of eclipsing pairs, with a program that repeats faulty answers ([viz.py](../code/calculated_eclipses/viz.py)) and with a star that must be found each time. VSX brought nothing new. The table stars.csv stays as it was published.

## Be careful with these

- **2054766303501360896 and 4163496148049014144** contain a short eclipsing pair too (3.2 and 7.6 days, Gaia DR3). A dark look inside their long windows can come from that. The score will be given with and without them.
- **2109736902721378560** (7 % loss) has a neighbour of magnitude 16.5 at 2.3 arcseconds. The eclipse could belong to the neighbour.
- For six stars the brightness alone would also fit twice the period, for fourteen half of it. There the period rests on Gaia's orbit. The six: 4892482291523157888, 2971999106910486144, 3026212451862811904, 5470101619844200576, 2077299587419963776 and 2177842164786000512. *(This point is Gemini's count, I did not repeat it.)*

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang; mistakes found by Gemini, an AI model made by Google. Not peer reviewed.*
