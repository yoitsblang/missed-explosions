# Three stars that cover each other

**Published 27 December 2026. The dates in [forecast.csv](forecast.csv) are frozen: they will not be changed, and corrections go into new files.**

In the constellation Cepheus, about 1,000 light years away, there is a faint reddish star of magnitude 14.4: Gaia DR4 2272770494020883328, also called TIC 256640669 (right ascension 327.8464, declination +71.7447). It is really three stars. Two small red ones circle each other every 6 days. A brighter orange one and this pair circle each other every 228 days. **All three orbits lie almost exactly edge-on to us, so all of them cover each other in turn.** Such a system is rare and useful: from the times and shapes of the shadows alone one can work out sizes, weights and orbits.

I found no earlier report of it (see below for what I could not check).

![Measured and calculated](three_stars.png)

## How it was found

The Gaia satellite lists the star as an ordinary double with a period of 227.5 days. From Gaia's orbit I calculated when one star should pass in front of the other and looked at the old recordings of those days ([calculated_eclipses](../calculated_eclipses/README.md)). The star was dark on the right days, but in several dips instead of one, and between them it showed small dips every 3 days. That can only be a third star.

## Does it hold? Three tests

A simple picture with fixed orbits did not fit. The three stars pull at each other, so I calculated their paths step by step from their gravity alone, for ten years, with the travel time of the light. One set of 22 numbers then describes 95 pieces of 13 months of TESS recordings and 371 ZTF pictures.

1. **Hidden data.** Fitted only to what was recorded before July 2024, the calculation gives the dips of November 2024 within 10 minutes of the final solution, with the right depths (upper right picture). It also predicts the single ZTF picture of 9 September 2025: 0.785 of the normal light, seen 0.771 ± 0.024. With data before April 2024 only, the error grows to at most 1.8 hours in the following year and a half, and one depth is off by a quarter (42 % instead of 33 %). The error limits of the forecast are set from these two tests, not from the much smaller formal errors.
2. **Pictures never used.** Six more ZTF pictures from 2018 and 2020 fall into calculated passages of a few per cent. All six agree (seen 0.959 to 0.998, calculated 0.963 to 0.983). Of 2,783 unused pictures only one is dark at a time when nothing should happen (23 August 2021, half the light, one single picture, unexplained).
3. **Two effects of gravity that nobody put in by hand.** The pair's own dips come up to 35 minutes late and 20 minutes early, in step with the 228 days. And they have become more than twice as deep since 2019, because the third star slowly tips the pair's orbit.

## What we know now

| | Bright star | Second | Third |
|---|---|---|---|
| Weight (Sun = 1) | 0.70 ± 0.04 | 0.43 ± 0.03 | 0.29 ± 0.02 |
| Size (Sun = 1) | 0.65 ± 0.02 | 0.44 ± 0.02 | 0.31 ± 0.02 |

The orbits are tilted against each other by 2.7 degrees. The big orbit is stretched (eccentricity 0.39), the small one almost a circle (0.007).

**How sure is this?** The ratios of weights and sizes come from the shadows. The scale of everything comes from Gaia's distance and from the assumption that these are normal small stars. Somebody with a big telescope can measure the speeds of the three stars and check the weights directly. There is also a second solution, in which the pair circles the other way round. It fits clearly worse (cost 4,748 against 4,642), but I cannot rule it out completely. The forecast gives both.

## The forecast

The best chances (times in UT at the Earth, middle of the dip):

| Date | Middle | Lasts | Darker by, best solution | Darker by, second solution |
|---|---|---|---|---|
| **25 July 2027** | 00:33 ± 1 h | 4 hours | **23 %** | 19 % |
| **26 July 2027** | 16:38 ± 1 h | 6 hours | **18 %** | 14 % |
| 5 January 2028 | 01:26 ± 2 h | 6 hours | 9 % | 8 % |
| **8 March 2028** | 12:20 ± 2 h | 7 hours | **39 %** | 36 % |
| 10 March 2028 | 04:45 ± 2 h | 3 hours | 12 % | 8 % |
| 21 October 2028 | 16:16 ± 2 h | 6 hours | 23 % | 19 % |
| 23 October 2028 | 09:46 ± 2 h | 5 hours | 24 % | 20 % |

All dates until June 2029 are in [forecast.csv](forecast.csv). The star never sets for places north of about 20 degrees, and a telescope of 20 cm with a camera is enough. The first dip of July 2027 suits Europe, the second one East Asia.

**And a slow one:** the pair's own small dips are at their deepest now (2.5 and 3.1 % in TESS, measured as in the picture). They will shrink to about 0.6 % by 2037 and then grow again, with a rhythm of about 24 years.

**Rules for the score, fixed now**

1. A passage counts as tested if somebody has a series of pictures with an error under 3 % per point that covers at least the time from 3 hours before to 3 hours after the given middle.
2. **Hit:** the deepest point lies inside the given limits (± 1 h in 2027, ± 2 h in 2028, ± 3 h in 2029) and the depth in red light is between 0.7 and 1.3 times the best solution.
3. **Miss:** anything else.
4. The forecast has succeeded if 25 and 26 July 2027 are both hits, and failed if either one is tested and is a miss.
5. If the depth of 25 July 2027 is below 20.7 % in the TESS band, the second solution was the better one.
6. The slow one fails if the deeper of the two small dips still measures more than 2.5 % in 2032.

## Who else, and what I could not check

- No match in VSX, in seven tables of triple stars on Zenodo, in "Eight new triply eclipsing triple star systems" (arXiv 2610.31200), in GitHub issues or in a Zenodo search for the star's numbers (27 December 2026).
- The star is in two lists of ordinary doubles, without a remark about a third star: the target table of munimtechnologies (Zenodo 25579765) and the test file of Keven Crick's eclipse ledger (Zenodo 25632274, one dip on another day).
- **Not checked:** the 13 compact triples of Pate (Zenodo 25662858, files closed) and the long unchecked TESS list of Kostov and others 2025 (arXiv 2506.05631). If the star is in one of them, the finder was first, and I will say so here.
- The missing light comes from the star's own place in the TESS pictures; the next stars are 54 arcseconds away.

**Files:** [solution.json](solution.json) (all numbers with their formal errors; the errors in the table above are wider on purpose), [light_tess.csv](light_tess.csv), [light_ztf.csv](light_ztf.csv), code in [code/three_stars](../code/three_stars).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed. Data: Gaia DR4 (ESA), TESS full-frame pictures through TESScut (NASA/MAST), ZTF through the SNAD viewer.*
