# Eclipses calculated from the wobble of the stars

> **Added 27 December 2026.** (1) A [blind test](BLIND_TEST.md) with a year of data I had never used: the dates hold. (2) Mistakes on this page, a better scoring program, and where on Earth each eclipse can be seen: [CORRECTIONS.md](CORRECTIONS.md). (3) Two more eclipses on 30 and 31 December 2026. (4) [Eleven more stars](MORE_STARS.md) with 25 dated eclipses. (5) **[Observers wanted for the night of 11 to 12 January 2027](WATCH_2027-01-12.md):** two eclipses in one night. The text below is left as it was first published.

**Made on 27 December 2026, 10:27 UT, before the eclipses it is about. [forecast.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/calculated_eclipses/forecast.csv) lists 302 eclipses of 87 stars from January 2027 to December 2028. The date of the commit on GitHub is the proof. The file will not be changed; results and corrections go into new files.**

Many stars are pairs that circle each other. If we happen to see the orbit exactly from the side, one star passes in front of the other once per round, and the light drops for some hours. If a round takes months or years, such an eclipse is easily missed: nobody knows on which night to look.

In December 2026 the Gaia satellite published how millions of stars wobble on the sky because of a companion. From such a wobble one can calculate the orbit, and from the orbit the nights of the eclipses. I did that for orbits seen from the side, and looked at old pictures of the ZTF telescope from exactly those nights.

![Eclipses of twelve of the stars](eclipses.png)

*Each dot is one picture. The nights are put on top of each other with the period of the orbit. The turquoise curve is another telescope, the TESS satellite, that happened to watch.*

## What came out

- **78 stars got darker on schedule in two or more different rounds.** The same rule with wrong dates finds 3 on average, so about 3 of the 78 may be false.
- **The control group stays quiet.** 452 stars have orbits tilted 10 to 20 degrees more, so no eclipse is possible. Not one of them repeats.
- **A second telescope agrees.** The TESS satellite happened to watch 36 of the calculated passages well enough. It saw 35 of them (the last one is just below my limit).
- **13 more stars** have only one dark night in ZTF, but TESS saw the light drop by a similar amount at a calculated date. I made this rule stricter once, because the first version let too many wrong dates through. Now wrong dates give 0.6 such stars.
- **Gaia's dates are honest.** The real eclipses lie as far from Gaia's own dates as Gaia's error bars say (spread 1.13 times the error, 1 would be perfect).

![Dark nights gather at the calculated dates](proof.png)

## What is new here, and what is not

**The idea is not new, and others were faster and bigger.** The largest work is *Eclipses by Appointment* by Snowstar38 (GitHub): 5,228 eclipsing stars, 918 of them from the same kind of Gaia orbits as here, published on 25 and 26 December 2026, a day before this page was begun. They looked in TESS; I looked in ZTF. Before that: M. Mukhanov (Zenodo 24876885, 24890386, 24923266), T. Chopard-Vilhem (22998328, 23342416, 24025988, 24615588), A. Wallner (24985641; 164,119 orbits from the older Gaia release), Morawski (23351697), Banyal and Surya (24547891), Crick (25632274, dates for 18 bright stars in 2027 to 2029, fixed in advance), R. Clinton (25548218, 25539040), R. Kadlec (25672350), Tekulapally (25226268), Rowan (arXiv 2612.19298), Kawahara and others (arXiv 2612.16695), Juenemann (Zenodo 25637048, from the brightness curves) and the Starbuster list of Sigurdsson. Thank you all. Much of this list was found by Gemini, an AI model made by Google, which searched the literature for me.

**28 of my 90 stars were reported by somebody else before**, the first three in the table below among them. 4 more stand in the variable star index VSX as something else, with another period. All are marked in the column `seen_before_by`. For the other 58 I had found no earlier report. **Corrected on 27 December:** 11 of these 58 are in the unvetted list of 900,000 TESS stars by Kostov and others (2025), so it is 47 ([CORRECTIONS.md](CORRECTIONS.md)). That is not a proof.

What this page adds:
1. **Slow pairs.** TESS looks at a place for a month and leaves again, so it seldom sees a slow pair twice. ZTF has looked every few nights since 2018. 54 of the 90 stars here have orbits over 300 days (the longest 1431 days).
2. **Another telescope.** Nearly all others looked in TESS. I found only one other search that starts from Gaia's orbits and uses ZTF pictures: Wallner's, for stars brighter than 13 in the older Gaia release.
3. A control group and a test with wrong dates, so that the number of false finds is known and not guessed.
4. Dates for all of them, with errors, fixed before the eclipses, and with rules for the score.

## Why it matters

The wobble gives the size and tilt of the orbit, the eclipse gives the sizes of the two stars. Add the speed from a spectrum, and both stars can be weighed without any model. For stars that are this far apart, and so did not disturb each other, that is rare. But somebody has to look on the right night.

## The next ones

| Middle (UT) | Star (Gaia DR4) | Brightness (G) | Position (2016) | How much darker | How long | Error of the time | First reported by |
|---|---|---|---|---|---|---|---|
| 2027-01-12 01:43 | 1634945894691822208 | 13.4 | 16:45:58, +64:50:49 | 13 % | 6 h | 0.2 h | Snowstar38 |
| 2027-01-12 04:38 | 421096911742904704 | 13.1 | 00:29:26, +54:39:48 | 41 to 46 % | 4 h | 0.4 h | Snowstar38 |
| 2027-01-18 02:22 | 2010520512486204672 | 12.9 | 23:19:53, +58:57:30 | 25 to 26 % | 5 h | 0.2 h | Mukhanov |
| 2027-01-19 06:33 | 2007978785210583680 | 14.1 | 22:29:30, +57:59:42 | 15 to 16 % | 13 h | 1.4 h | - |
| 2027-01-19 16:35 | 2303758408184314624 | 13.0 | 21:27:19, +85:16:37 | 28 % | 14 h | 2.0 h | Wallner |
| 2027-01-20 21:16 | 1591206531864817536 | 13.6 | 14:37:39, +47:55:27 | 34 to 37 % | 5 h | 0.1 h | - |
| 2027-01-29 22:15 | 1928017729779999488 | 13.6 | 22:53:15, +37:54:07 | 42 to 44 % | 6 h | 0.5 h | Sigurdsson |
| 2027-01-30 05:33 | 1999294601848951424 | 13.3 | 23:59:43, +59:21:41 | 17 to 18 % | 28 h | 2.0 h | Clinton |
| 2027-02-04 01:24 | 1070775620802324224 | 13.3 | 09:41:55, +68:35:01 | 24 to 27 % | 6 h | 0.1 h | Mukhanov |
| 2027-02-05 06:31 | 1969391458988290816 | 13.5 | 21:10:24, +41:54:19 | 8 % | 16 h | 0.4 h | Snowstar38 |
| 2027-02-10 01:00 | 2009653959883451392 | 13.2 | 23:25:07, +58:17:40 | 16 to 17 % | 12 h | 0.5 h | - |
| 2027-02-10 13:24 | 97233077419488640 | 12.8 | 01:49:08, +21:00:49 | 13 to 14 % | 4 h | 0.2 h | Snowstar38 |

The times are the middle of the eclipse, in normal world time (UTC). The light changes over hours, so nobody needs a stopwatch.

**If you watch one:** a picture every five minutes from three hours before to three hours after is best, but one single picture in the window also helps, also when nothing happens.

## Rules for the score, fixed now

1. **Hit:** inside the window (two errors plus half an eclipse on each side) the star is darker by at least half of the listed depth. **Miss:** the window was watched without a gap longer than half of the eclipse, and that did not happen. **Open:** everything else.
2. One good night is enough for a hit, but a miss needs many. So counting hits alone would flatter me. Therefore **every night counts, whatever it shows:** for each look near a date the forecast gives a chance that the star is dark. The number of dark looks must fit the sum of the chances, and the squared error must be smaller than that of an opponent who only knows how much of its time the star spends in eclipse.
3. **Success** means both parts of rule 2 (the number inside the 95 % range), over all looks until the end of 2028. I tried the program on invented skies: a true forecast passed 58 of 60 times, a forecast with wrong nights and one without eclipses failed. **Failure** means one of them does not hold, and then I say so here.
4. About 1 in 20 good dates will lie outside its window by chance.

The program is here: [score.py](score.py). First score in about March 2027, when the ZTF pictures of January are public.

## How sure is each star?

- **Grade A (48 stars):** seen in three or more rounds, or in two with TESS among them. **Grade B (37):** two rounds in ZTF and nothing else. **Grade C (5):** one dark night in ZTF and one passage in TESS. The false ones, about 3 or 4 by the test with wrong dates, are most likely among B and C.
- 4 stars are listed in VSX with a short period (3 to 15 days). I tested it: those short periods do not explain the dark nights. Their eclipses last one to six days.
- One star of the 78 does not keep simple time. It is left out and will be looked at alone.
- Two stars closer together than about 2 arcseconds are one point in ZTF. Then the real eclipse is deeper than listed.
- Gaia cannot say which of the two stars is in front. The list gives only the kind of eclipse that was really seen. The other half of the orbit may bring a second, usually weaker one.

## Data and method

Gaia DR4 `nss_two_body_orbit` (period over 40 days, error of the tilt under 2 degrees, 3,682 orbits with usable ZTF pictures), ZTF data release 24 through the SNAD service, TESS full-frame images through TESScut. The rules were written down before the first light curve was opened ([rules](rules.md)). Clock: ZTF times were moved to the clock of TESS (barycentric), the forecast is given in normal time (UTC) for the Earth.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed. Data: ESA/Gaia/DPAC (Gaia DR4), ZTF data release 24 through SNAD, NASA TESS through MAST, AAVSO Variable Star Index.*
