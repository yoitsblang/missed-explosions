# A second witness, part 2: 63 slow star pairs, and their eclipses on glass plates since 1916

Many stars are pairs that circle each other. If we see the orbit from the side, one star covers the other once per round and the light drops for some hours. If a round takes months, one drop proves little. Only a second one on the right date makes it a clock.

Snowstar38 ([Eclipses by Appointment](https://github.com/Snowstar38/eclipses-by-appointment)) has a list of stars that showed **one** convincing eclipse to the TESS satellite and wait for a second. In [part 1](../second_witness/README.md) I asked the ZTF telescope in California. It cannot see the far south, and bright stars blind it. So here I asked **ASAS-SN**, which photographs the whole sky, and whose new [Sky Patrol V3](https://asassn-v3.ifa.hawaii.edu/) hands out 13 years of measurements.

![63 stars](seen_again.png)

## What came out

| | Tested | Dark again in ASAS-SN | Expected by pure luck |
|---|---|---|---|
| Never tested before | 135 | **60** | 0.75 |
| Tested with ZTF, not seen there | 72 | **10** | 0.35 |
| Control: already seen again by ZTF | 31 | 17 | |

"By pure luck" was measured with 40 wrong dates for every star. The [rules](rules.md) were written before the data were fetched.

Of the 70 I use **63**. One is wrong or doubtful (see below), three have a second possible period, three look weak by eye. For **43 of the 63 I found no earlier report of a second eclipse**. 18 others are also on newer lists by Snowstar38, two on my own earlier pages. "I found none" is not a proof that nobody has it.

## Three checks

**1. The TESS satellite itself.** From the new periods I calculated when TESS should have caught another eclipse, and then looked at its pictures. 31 calculated eclipses fell into months when TESS was watching: **23 were there, 7 unclear, 1 missing**. At 2,213 wrong times in the same pictures 6 looked like an eclipse. Two of the 23 I had seen by hand before the test. The missing one is TIC 398962175, a faint star in a crowded place, where my small measuring circle does not see the eclipse that is known either, so it decides nothing. List: [tess_check.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/second_witness_2/tess_check.csv).

**2. Snowstar38's newer lists.** I compared them after my result was finished. Of the 19 stars on both, 17 have the same period to within three minutes. **One of mine is wrong or doubtful:** TIC 381008526, 80.15 days here, 80.42 there. For one we disagree: TIC 133486339. Snowstar38 rejected a repeat with 54.33 days; with 54.31 days I find two more eclipses in TESS (sectors 8 and 110).

**3. Glass plates.** Harvard photographed the sky on glass from 1885 to 1992, and the project DASCH has measured these plates. I ran the clocks of 104 deep eclipses (this page, part 1 and the [calculated eclipses](../calculated_eclipses/README.md)) backwards for up to 130 years, with [rules](rules_plates.md) fixed first.

![Old plates](old_plates.png)

- 83 had enough plates to try. For most of them the plates cannot decide: a short eclipse of a faint star is rarely caught. I measured this by hiding made-up eclipses in the real data. **For only five of the 83 would the test find an eclipse at least half of the time. All five were seen**, 0.01 were expected by luck.
- Clear to the eye: **TIC 330488259** (dark in 1934, 1951, 1968 and 1982), **TIC 443484100** (1916, 1925, 1944), **TIC 347620870** (1926, 1932, 1936, 1943). Weaker, they pass the rule but the plates scatter a lot: TIC 159095971 and TIC 345653122.
- Neighbouring stars on the same plates have normal light: within 0.04 mag on average, while the five were 0.14 to 0.63 mag fainter. For TIC 159095971 there is only one neighbour of similar brightness.
- Their periods are now known up to 17 times better. Within the errors all five clocks have kept time for a century, so there is no sign of a third star that pulls.
- Lists: [plates.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/second_witness_2/plates.csv) (every plate during a calculated eclipse of the five), [plates_all_tested.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/second_witness_2/plates_all_tested.csv) (all 104).

![A plate of 1944](star_1944.png)

## The next eclipses, fixed now

[forecast.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/second_witness_2/forecast.csv) lists **487 eclipses of the 63 stars from 28 December 2026 to the end of 2028**. It was made on 27 December 2026; the date of the commit is the proof. **It will not be changed.** Corrections and results go into new files.

Grade A (27 stars): confirmed by a third source (TESS, plates or Snowstar38). B (27): at least two dark rounds in ASAS-SN. C (9): one dark round only, or one round with normal light among dark ones.

[visibility.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/second_witness_2/visibility.csv) tells for each eclipse how far the Sun is and where the sky is dark. 82 of the 487 cannot be seen from any of nine places. Some good ones, with the middle of the eclipse in a dark sky:

| Middle (UT) | Star | Position | Brightness G | Darker by | Lasts | Where |
|---|---|---|---|---|---|---|
| 28 Dec 2026, 12:07 | TIC 459829588 | 14 09 +20.9 | 13.2 | 27 % | 6 h | California |
| 23 Jan 2027, 17:21 | TIC 243343424 | 13 39 -43.9 | 11.7 | 32 % | 11 h | Australia |
| 4 Feb 2027, 12:32 | TIC 153354542 | 08 03 -27.9 | 10.8 | 21 % | 12 h | Australia |
| 11 Feb 2027, 04:17 | TIC 159095971 | 08 08 +41.0 | 10.4 | 18 % | 6 h | North America, Europe |
| 7 Mar 2027, 01:30 | TIC 440849612 | 07 18 +14.5 | 13.5 | 23 % | 6 h | eastern US, Canary Islands, Chile |
| 13 Mar 2027, 20:10 | TIC 177620360 | 07 05 -2.7 | 13.6 | 53 % | 9 h | Europe, South Africa |
| 18 Mar 2027, 00:33 | TIC 246748500 | 18 55 -45.6 | 13.5 | 23 % | 7 h | South Africa |

**How it will be judged:** [score_asassn.py](score_asassn.py) asks ASAS-SN after each eclipse. The forecast is good if at least 80 % of the looks that decide show a dark star, bad if under 50 %. Tried on 735 eclipses of the last three years (the same data that made the clocks, so this tests only the program): 68 dark, 0 normal, 5 unclear, 662 without a look. So expect about one eclipse in ten to be caught.

**First score, 30 December 2026.** The first eclipse of the forecast (28 December, 12:07 UT) came back with no measurement, and the reason turned out to be that ASAS-SN's public light curves run behind: on the first seven stars of the forecast the last published point was 2 to 82 days old, median 19. The scoring now waits for each star's own curve to reach past its eclipse instead of counting days on a calendar, and says how many days short each waiting eclipse is. What counts as a hit is unchanged, and the change was made before any eclipse had been scored. Both the measurement and the change are written out in [rules.md](rules.md).

## What this does not say

- The stars and their first eclipse are the finds of Snowstar38. 35 of the 63 are also in the unvetted list of Kostov and others ([2025](https://arxiv.org/abs/2506.05631)). New here are the second eclipse, the period and the dates.
- For the 137 tested stars that were not seen again, ASAS-SN decides nothing.
- ASAS-SN pixels are 8 arcseconds wide. In crowded places the dark star could be a close neighbour.
- TIC 449392169 is in the ASAS-SN catalogue as a rotating star with 217.2 days, not the 327.9 days found here, and rests on one dark round. Careful.
- TIC 156016087 shows some normal points inside the eclipse.
- The first draft of the TESS check used another data source; the change is written down in the rules, with the time.

## Sources

ASAS-SN Sky Patrol V3 (Shappee and others 2014; Kochanek and others 2017). TESS pictures from MAST (TESScut, Brasseur and others 2019). Orbits: Gaia DR4 (ESA). *This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool.* Right photo of the 1944 picture: Digitized Sky Survey 2.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
