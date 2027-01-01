# Corrections to the three stars

**27 December 2026, about seven months before the first date that counts.** Google's Gemini went through the page, the table and the program line by line and calculated the three paths with two programs of its own. I checked each of its points. [forecast.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/three_stars/forecast.csv) stays as it was.

**What stands:** three stars, the orbits, all 16 dates (its own calculation agrees within 4.4 minutes) and the rules.

## What was wrong

1. **The colour of the depths.** The column "depth in red light" in forecast.csv is not for red light. It is for the near-infrared band of the TESS satellite. In red light the two small stars count less than half as much. When a small star covers the bright one, red light drops a little more than printed (25 July 2027: 24.5 % instead of 22.8 %). When the bright star covers a small one, it drops less than half as much (5 January 2028: 4.2 % instead of 8.9 %). The right depths for red, green and TESS are in [forecast_depths_2026-12-27.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/three_stars/forecast_depths_2026-12-27.csv).
2. **The test with hidden data** was weaker than I wrote. The two fits to early data started close to the solution that already knew all data. So I ran it again from random starts, with early data only (result added the same day, 09:20 ET; program [tbblind.py](../code/three_stars/tbblind.py), 45 minutes each):

   | Data until | Random starts | Fitted to the end | Best cost | Cost of the known solution | Next best, different solution | Later passages, off by |
   |---|---|---|---|---|---|---|
   | 31 March 2024 | 86 | 27 | 2,143.3 (once) | 2,143.3 | 2,327.8 | 12 passages: 10 to 105 minutes |
   | 9 July 2024 | 76 | 33 | 3,569.2 (twice) | 3,569.0 | 3,638.2 (the pair turns the other way) | 8 passages: 5 to 25 minutes |

   Depths: with data until July 2024 all eight are right within 1.5 points. With data until March 2024 nine of twelve are, and three come out too deep (42 % instead of 33 %, 40 % instead of 33 %, 22 % instead of 17 %). The claim in the README holds: somebody with only the early data would have found this solution and these dates. **What the starts knew:** the period and the timing of the 6-day pair, which I had read off all TESS months at first sight, and Gaia's orbit for the wide pair. Weights, sizes, tilts and brightness were drawn at random.
3. **The second solution** looked worse than it is. Of the 106 points of difference 27 come from an assumption that I had not mentioned: that both orbits turn the same way. The data alone make 80.
4. **Missing credit.** Shahaf and others had this star in their tables in 2023 and 2024 as a probable triple, from Gaia's orbit alone. Kostov and others had its number in a list of 900,000 unchecked recordings with something like an eclipse. I had written that I could not check that list. Now it is checked.
5. **Neighbours.** "The next stars are 54 arcseconds away" is true only for stars brighter than magnitude 18.5. Seven faint ones are closer. None is bright enough to make these dips.
6. **Left out before:** one spoiled month of TESS recordings (sector 24), a passage of only 1.0 % on 24 October 2028 at 02:25 UT, and the ties between size, weight and brightness of normal stars that the fit uses.
7. **Small things.** The star never sets north of 18 degrees, not 20. The rhythm of the slow dips is 22 to 23 years, not 24. The column "MJD at Sun" is for the centre of mass of the solar system (at most 4 seconds of difference).

## How the rules are read from now on

- **Rule 2 (depth in red light)** uses the corrected red depths. For the two dates that decide, 25 and 26 July 2027, a hit must fit the corrected **and** the first printed number, so that the correction cannot help me: 17.2 to 29.6 % and 13.7 to 23.5 %.
- **Rule 1 (six hours of pictures):** on 25 July 2027 the night is too short for that in most of Europe. From one place only the south of Spain and Portugal and north-west Africa have it dark all the time. Pictures of two or more telescopes in the same colour may be put together, and twilight is fine if the errors stay under 3 %.
- **Rule 5 (which solution, 20.7 %)** is for the TESS band after foreign light has been taken off. For raw TESS pictures the two solutions give 21.2 and 19.3 %, so there the line is 20.3 %.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. The check was done by Gemini, an AI model made by Google.*
