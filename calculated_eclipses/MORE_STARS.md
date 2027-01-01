# Eleven more stars

**Made on 27 December 2026. [forecast_addition_2.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/calculated_eclipses/forecast_addition_2.csv) lists 25 eclipses of these 11 stars from January 2027 to December 2028. The date of the commit on GitHub is the proof. The file will not be changed; results and corrections go into new files.**

The [first list](README.md) had stars that got darker in two rounds of their orbit in ZTF pictures, or once in ZTF and once in TESS. 493 other stars had only one dark night at a calculated time. For those I looked in two more places: in ZTF's alerts about missing light, which cover the last year, and in months of TESS light around the other calculated times. I also ran the rest of the Gaia list, 9,034 stars with ZTF light curves, through the same rule.

| Star (Gaia DR4) | TIC | Brightness (G) | Position (2016) | Grade | Seen | Round (days) | Length | Darker (green / red) | Seen before by |
|---|---|---|---|---|---|---|---|---|---|
| 527837878522460160 | 407162146 | 13.56 | 00:26:39, +66:12:30 | A | 3 rounds in ZTF | 852.86 ± 0.10 | 6.8 days | 41 % / 30 % | – |
| 542705509111001344 | 369355182 | 13.66 | 03:25:15, +69:50:28 | C | 1 round in ZTF, 1 in TESS (sector 59) | 168.20 ± 0.01 | 10 h | 7 % / 11 % | Sigurdsson (Starbuster list) |
| 180631313562035840 | 2095008 | 13.97 | 05:16:41, +32:16:59 | A | 3 rounds in ZTF | 1239.33 ± 0.07 | 2.1 days | 17 % / 25 % | – |
| 1089815794942005376 | 85144277 | 13.27 | 07:30:33, +65:45:14 | C | 1 round in ZTF, 1 in TESS (sector 47) | 311.38 ± 0.01 | 13 h | 25 % / 20 % | – |
| 3559883269628596736 | 308098970 | 13.64 | 11:13:46, -15:27:03 | C | 1 round in ZTF, 1 in TESS (sector 90) | 143.10 ± 0.01 | 6 h | 14 % / 14 % | – |
| 1704665205455062400 | 441723485 | 14.02 | 17:02:19, +76:15:28 | C | 1 round in ZTF, 1 in TESS (sector 74) | 614.23 ± 0.17 | 34 h | 8 % / 7 % | Snowstar38 (one eclipse) |
| 1349593696384699904 | 285012342 | 14.76 | 17:58:31, +45:02:26 | A | 3 rounds in ZTF, 1 in TESS (sector 79) | 572.74 ± 0.02 | 22 h | 35 % / 37 % | – |
| 4605162414082930944 | 180805457 | 15.48 | 18:12:22, +34:13:46 | A | 3 rounds in ZTF, 1 in TESS (sector 74) | 433.95 ± 0.01 | 12 h | 14 % / 15 % | – |
| 2051159252524205312 | 121998964 | 14.87 | 19:18:02, +37:15:11 | A | 3 rounds in ZTF | 1039.98 ± 0.03 | 2.5 days | 31 % / 28 % | – |
| 4188121776841496704 | 99960617 | 13.21 | 19:28:23, -10:49:19 | B | 2 rounds in ZTF | 651.44 ± 0.06 | 2.3 days | 19 % / 17 % | – |
| 4314937317737007872 | 26843551 | 13.63 | 19:31:20, +11:33:19 | C | 1 round in ZTF, 1 in TESS (sector 54) | 140.21 ± 0.01 | 9 h | 10 % / 10 % | Snowstar38 (one eclipse); unvetted in Kostov and others 2025 |

- **Grade A:** three rounds, or a second telescope as well.
- **Grade B:** two rounds, ZTF only. This star was dark in green and red light both times. Wrong dates give 0.3 stars that good in the whole list (A and B together).
- **Grade C:** one round in ZTF, and TESS saw the light drop at the calculated time of another round. The drop is more than 22 times the noise in each case, and it is on the star itself and not beside it.
- With the new test I also **dropped three stars** that had looked good: TESS watched at the right time and saw nothing.

## The ones in 2027

| Middle (UT) | Star (Gaia DR4) | Brightness (G) | Length | Error of the time | Darker (green) |
|---|---|---|---|---|---|
| 2027-01-25 08:16 | 542705509111001344 | 13.66 | 10 h | 2.8 h | 7 % |
| 2027-02-17 03:20 | 4314937317737007872 | 13.63 | 9 h | 2.8 h | 10 % |
| 2027-02-23 10:41 | 1089815794942005376 | 13.27 | 13 h | 1.9 h | 25 % |
| 2027-03-11 10:41 | 2051159252524205312 | 14.87 | 2.5 days | 0.9 h | 31 % |
| 2027-03-12 00:46 | 3559883269628596736 | 13.64 | 6 h | 0.7 h | 14 % |
| 2027-06-06 16:42 | 1704665205455062400 | 14.02 | 34 h | 7.6 h | 8 % |
| 2027-07-07 08:10 | 4314937317737007872 | 13.63 | 9 h | 3.0 h | 10 % |
| 2027-07-12 13:15 | 542705509111001344 | 13.66 | 10 h | 3.1 h | 7 % |
| 2027-07-19 00:03 | 1349593696384699904 | 14.76 | 22 h | 1.7 h | 35 % |
| 2027-08-02 03:17 | 3559883269628596736 | 13.64 | 6 h | 0.8 h | 14 % |
| 2027-08-16 23:36 | 4605162414082930944 | 15.48 | 12 h | 0.4 h | 14 % |
| 2027-11-24 13:23 | 4314937317737007872 | 13.63 | 9 h | 3.2 h | 10 % |
| 2027-12-23 05:28 | 3559883269628596736 | 13.64 | 6 h | 0.9 h | 14 % |
| 2027-12-27 17:57 | 542705509111001344 | 13.66 | 10 h | 3.4 h | 7 % |
| 2027-12-31 19:40 | 1089815794942005376 | 13.27 | 13 h | 2.2 h | 25 % |

The longest is 527837878522460160: it takes 2.3 years for one round and then stays dark for almost seven days. Its next eclipse is around 22 April 2028.

## Who was first

One star, 542705509111001344, is in the Starbuster list of Sigurdsson. For two others, 1704665205455062400 and 4314937317737007872, Snowstar38 has one eclipse each in *Eclipses by Appointment*; here is the second. The last one is also among the 900,000 unvetted stars of Kostov and others (2025). For the other eight I found no earlier report in VSX, Chen and others (2020), Gaia's own list of eclipsing stars, Kostov's lists, Snowstar38's files, the TESS list of Villanova University (asked on 27 December 2026) or the issues on GitHub. That is not a proof.

The idea of calculating eclipses from Gaia's orbits is not mine either: see [who did it before](README.md#what-is-new-here-and-what-is-not).

## What is not proven

- No spectrum exists of any of them, as far as I know. "Eclipse" is what the light curve and the orbit together say.
- The error of the time holds if my model of the eclipse is right. In the [blind test](BLIND_TEST.md) of the first list the dates held.
- I left one more star out, 1994228327145665280. It got dark twice at about the right times, but the two dimmings do not fit one simple clock. It may be a system of three stars.

The scoring rules are the same as for the first list ([rules.md](rules.md), `score2.py`). How these stars were chosen, written down step by step before each look: [more_stars_rules.md](more_stars_rules.md).

---

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: Gaia DR4 (ESA/Gaia/DPAC), ZTF (IRSA, and alerts through ALeRCE), TESS (NASA/MIT, MAST).
