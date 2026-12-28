# The flashes behind the dust glows

<!-- register -->
**12 of the 65 unregistered flashes have official names now** (state: 28 December 2026, 18:00 UT). Brandon Lang reported them to the Transient Name Server on 28 December 2026 ([list](../register/README.md)). The others wait, mostly because their light curve is too short or too noisy for a clean report.
<!-- /register -->

When something very bright flares up in the middle of a galaxy, its light warms the dust around it. The dust then glows in infrared light, for years. It is an echo of the flash. Infrared satellites have seen hundreds of such glows, but for most of them nobody ever reported the flash itself. Was it hidden behind the dust, or did it just go unnoticed?

I checked 297 of these glows, from about 2018 on, in the public light curves of the Zwicky Transient Facility (ZTF), a survey telescope in California. **In 101 of them, one in three, the galaxy did flash in visible light. 65 of these flashes are not in the official register.** Thirty-six of the 65 are clean cases, shown below, and for 26 of those I found no earlier report of the flash at all.

## Who was first

- The **glows** are not mine. They come from the catalogue *Flaires* by [Necker and others 2025](https://doi.org/10.1051/0004-6361/202451340), 823 infrared flares found with the NEOWISE satellite.
- The **question** is not mine either. On 7 December 2026 [Majumdar, Wyrzykowski and Gromadzki](https://arxiv.org/abs/2612.10806) published "Optically dark or optically missed?". They used the new Gaia data, which run from 2014 to early 2020, and found flashes for 19 of 87 glows that had none on record. That is about one in five, and they say it is a lower limit. I had not seen their paper when I did this search. Theirs has better positions, colours and even spectra.
- **What is new here:** another telescope, later years (the glows with a flash began between late 2017 and mid-2021) and more galaxies. One clean flash is on both lists, J153653.09+315115.6. For the unreported glows I get 65 of 255, one in four, which fits their number.
- Some flashes were in tables of ZTF flares before, without the glow or without a class: [van Velzen and others 2024](https://arxiv.org/abs/2111.09391) and [Anilkumar and others 2026](https://arxiv.org/abs/2607.28510). The table says which.

## Do the flashes belong to the glows?

![Timing](timing.jpg)

My search did not know when each glow began. It took any flash between 2018 and 2025. Still, 64 of the 101 flashes were brightest within half a year of the start of the glow. If the two had nothing to do with each other, 29 would be expected, and in 20,000 random shuffles it was never more than 48. (NEOWISE looked only twice a year, so the start of a glow is known to about half a year.)

Two more tests:

- **Ordinary galaxies.** The same search on 418 quiet galaxies without a glow gave 3 flashes, less than one in a hundred.
- **Known ones.** Of 42 glows whose galaxy has an entry in the register, the search found a flash in 36.

It does miss things. Four of the flashes in the Gaia paper belong to glows I tested, and my search caught only one of those four. So one in three is a lower limit too.

## The 36 clean ones

![Light curves 1](flashes_1.jpg)

![Light curves 2](flashes_2.jpg)

*Upper half of each panel: extra visible light, green and red (ZTF). Lower half: extra infrared light at 3.4 (orange) and 4.6 (purple) micrometres (NEOWISE, until August 2024). Dotted line: start of the glow in the Flaires catalogue. Zero is the usual level of the whole galaxy over all quiet years. J030741 has a steady rest that never went out after the flash ([torn_stars](../torn_stars/README.md)); it counts as "quiet" here, so this picture does not show it.*

| Galaxy (ZTF alert name) | Place (J2000, degrees) | Redshift | Flash brightest | Magnitude of the flash | Glow began | Infrared 3.4 µm | Known before |
|---|---|---|---|---|---|---|---|
| J004647.21+151846.1 (ZTF19abdyhfe) | 11.69672 +15.31287 | ~0.34 | 2019-07 | 20.4 | 2019-07 | ×3.88 | **nothing found** |
| J005356.67+295011.5 | 13.48622 +29.83651 | ~0.32 | 2019-10 | 21.3 | 2019-12 | ×2.16 | **nothing found** |
| J010632.13+271928.3 | 16.63389 +27.32456 | ~0.12 | 2018-11 | 20.2 | 2018-12 | ×2.17 | **nothing found** |
| J020958.46+041216.9 (ZTF20acmpnxp) | 32.49361 +4.20474 | ~0.11 | 2018-07 | 21.1 | 2018-07 | ×1.78 | **nothing found** |
| J023709.98+093351.7 | 39.29166 +9.56442 | ~0.15 | 2018-08 | 21.3 | 2018-07 | ×3.16 | **nothing found** |
| J030741.17+391058.7 (ZTF20aapdqlk) | 46.92156 +39.18288 | ? | 2020-06 | 19.5 | 2020-08 | ×4.73 | flash: Anilkumar+ 2026 |
| J031424.04-143910.7 (ZTF19abpnsbb) | 48.60014 -14.65302 | ~0.29 | 2020-01 | 19.7 | 2019-08 | ×2.58 | flash: van Velzen+ 2024; flash: Anilkumar+ 2026 |
| J034553.44+084157.6 (ZTF20abxksqh) | 56.47272 +8.69934 | ~0.22 | 2018-07 | 20.2 | 2018-08 | ×2.71 | **nothing found** |
| J043008.65-152449.0 | 67.53614 -15.41359 | ~0.26 | 2020-01 | 20.6 | 2020-01 | ×4.04 | **nothing found** |
| J044102.40+055910.5 | 70.26001 +5.98624 | ~0.14 | 2018-11 | 20.4 | 2017-09 | ×1.96 | **nothing found** |
| J044504.91-213248.4 | 71.27023 -21.54663 | ~0.56 | 2018-11 | 20.7 | 2018-02 | ×2.8 | **nothing found** |
| J050942.99-105353.1 | 77.42905 -10.89816 | ~0.22 | 2019-09 | 21.0 | 2019-09 | ×1.85 | **nothing found** |
| J051101.46-144626.3 (ZTF19abuzxdn) | 77.75608 -14.77396 | ~0.18 | 2018-09 | 19.2 | 2018-02 | ? | **nothing found** |
| J065257.81+564141.7 (ZTF19abqyosy) | 103.24090 +56.69494 | 0.1515 | 2019-09 | 19.9 | 2019-10 | ×3.31 | flash: van Velzen+ 2024; flash: Anilkumar+ 2026 |
| J070513.59+085011.2 (ZTF18aczwyjm) | 106.30667 +8.83648 | ~0.35 | 2018-04 | 19.3 | 2018-03 | ×2.76 | **nothing found** |
| J081016.72+490819.5 (ZTF18abtnfnq) | 122.56962 +49.13879 | ~0.12 | 2018-09 | 19.6 | 2018-10 | ×3.56 | flash: Anilkumar+ 2026 |
| J082358.62+514252.0 (ZTF18acegbez) | 125.99435 +51.71438 | ~0.47 | 2018-11 | 20.5 | 2019-03 | ×1.82 | **nothing found** |
| J085040.09+254753.6 (ZTF19aahuguh) | 132.66704 +25.79828 | ~0.27 | 2019-11 | 19.6 | 2019-04 | ×1.68 | flash: van Velzen+ 2024; flash: Anilkumar+ 2026 |
| J094045.52-043910.0 | 145.18965 -4.65278 | ~0.16 | 2018-05 | 20.3 | 2018-04 | ×3.1 | **nothing found** |
| J102713.78+150533.1 (ZTF20aaostow) | 156.80730 +15.09245 | 0.1839 | 2020-03 | 19.9 | 2020-04 | ×3.11 | flash: Anilkumar+ 2026; listed as an active core |
| J103116.41+322911.6 (ZTF18acnngra) | 157.81847 +32.48661 | ? | 2018-04 | 19.6 | 2018-04 | ×3.28 | listed as a possible quasar |
| J104820.88+282106.6 (ZTF20aacxwbj) | 162.08704 +28.35185 | ~0.28 | 2020-02 | 20.4 | 2020-04 | ×2.53 | **nothing found** |
| J105515.41+694802.1 | 163.81419 +69.80053 | ~0.17 | 2019-07 | 20.8 | 2019-10 | ×3.38 | **nothing found** |
| J112200.67+484319.6 (ZTF19aazwvzp) | 170.50299 +48.72208 | ~0.17 | 2019-07 | 20.2 | 2019-11 | ×1.83 | **nothing found** |
| J113912.40+462823.5 (ZTF19aadefsh) | 174.80167 +46.47327 | ? | 2018-06 | 20.9 | 2018-05 | ×2.18 | **nothing found** |
| J114211.66+174833.9 (ZTF20actllvy) | 175.54860 +17.80947 | ~0.22 | 2021-04 | 19.9 | 2020-12 | ×1.56 | flash: Anilkumar+ 2026 |
| J115139.11-021249.4 | 177.91299 -2.21365 | ~0.22 | 2019-01 | 20.6 | 2019-05 | ×3.92 | **nothing found** |
| J122651.90+403710.3 | 186.71632 +40.61955 | ~0.11 | 2019-02 | 20.6 | 2019-05 | ×9.74 | **nothing found** |
| J141537.79+374406.4 (ZTF18aahkkjm) | 213.90749 +37.73516 | ? | 2018-07 | 20.0 | 2018-06 | ×1.89 | listed as a possible quasar |
| J153653.09+315115.6 (ZTF18absdbcj) | 234.22124 +31.85440 | ~0.10 | 2019-01 | 20.7 | 2019-01 | ×2.73 | flash: Majumdar+ 2026 |
| J162343.77+321006.6 | 245.93239 +32.16852 | ~0.23 | 2019-02 | 20.5 | 2019-02 | ×1.79 | **nothing found** |
| J164442.04+012912.4 | 251.17508 +1.48677 | ~0.11 | 2018-05 | 20.5 | 2018-02 | ×2.05 | **nothing found** |
| J170859.29+315215.0 (ZTF20abcdmnj) | 257.24710 +31.87084 | ~0.27 | 2020-06 | 20.4 | 2020-02 | ×2.09 | **nothing found** |
| J224300.62-125800.5 (ZTF20abmryrr) | 340.75259 -12.96680 | ~0.30 | 2018-09 | 19.7 | 2018-11 | ×4.03 | **nothing found** |
| J231703.06+261401.2 (ZTF19abatgyh) | 349.26276 +26.23373 | ~0.18 | 2019-06 | 20.2 | 2019-06 | ×5.8 | flash: van Velzen+ 2024 |
| J235410.21+162837.0 (ZTF20abjcjxw) | 358.54248 +16.47694 | ~0.10 | 2020-11 | 19.9 | 2020-12 | ×1.45 | flash: Anilkumar+ 2026 |

"~" means that the redshift is only estimated from the colours of the galaxy. "Glow began" is the first NEOWISE visit that saw it. "Infrared" is the highest level compared with the normal one. "Flash brightest" is what ZTF saw. Where the flash was already fading when ZTF started in spring 2018, the true peak was earlier.

**Worth a second look**

- **J081016.72+490819.5**: bright (magnitude 19.6), quiet before, fades smoothly over a year, in a galaxy with the infrared colour of a normal, quiet one.
- **J231703.06+261401.2**: the strongest glow in the set, almost six times the normal infrared light. The flash took more than three years to fade.
- **J122651.90+403710.3**: the infrared light rose almost tenfold, and since 2022 it has been climbing a little again.
- **J104820.88+282106.6**: slow rise, slow fall, the same in green and red.
- **J065257.81+564141.7** flared twice and glowed twice. It has [its own page](../flared_twice/README.md).

## Six glows that nobody has listed

The Flaires catalogue uses infrared data until early 2022. NEOWISE went on until August 2024. So I also looked the other way round: I took about 4,800 flares at galaxy centres that ZTF had seen, and checked whether the dust glowed afterwards. Besides many flickering cores this gave six flares with a glow that began in 2022 or 2023. None of them is in the register, and I found the glow on no list. Two of the galaxies, ZTF22acaigpl and ZTF22aaylobi, are in the table of active cores of Anilkumar and others.

![Late glows](late_glows.jpg)

| ZTF name | Place (J2000, degrees) | Redshift | Flash | Colour (green/red) | Infrared at 3.4 and 4.6 µm | Note |
|---|---|---|---|---|---|---|
| **ZTF23aabljkg** | 227.67222 +4.90731 | ~0.22 | spring 2023, magnitude 20.1 | 1.0 to 1.3 for more than a year | ×1.5 and ×1.9 | infrared colour of a quiet galaxy; a smaller second hump in 2024, a little light left in 2025 |
| **ZTF23abkgkae** | 119.42786 +51.33364 | ~0.5 | slow, late 2023, magnitude 20.6 | 1.1 to 1.3 | ×1.6 and ×1.5, still rising in March 2024 | gone in 2025 |
| ZTF23aacuzmi | 275.29144 +45.05924 | ~0.28 | January 2023, magnitude 20.0, and again in early 2024 | 0.9 to 1.0 | ×2.0 and ×2.0 | infrared colour of a weak active core; now a little fainter than before the flare |
| ZTF23aaxsejp | 355.21724 +14.04125 | ~0.24 | second half of 2023, magnitude 20.4 | 0.9 to 1.1 | ×1.6 and ×1.6, still rising | infrared colour of an active core |
| ZTF22acaigpl | 212.30310 +38.07065 | ~0.23 | early 2023, magnitude 19.4 | 0.8 to 0.9 | ×2.2 and ×2.7 | the infrared was already restless from 2019 on |
| ZTF22aaylobi | 259.10668 +26.34232 | ~0.29 | late 2022, magnitude 19.7 | 0.6, later 0.4 | ×1.7 and ×1.6 | red: a supernova, or much dust |

The first two are the best cases for a torn star.

## Most of them stayed blue

An ordinary supernova turns red fast. A month after its peak a type Ia gives only about a third as much green light as red light. I measured the colour of the clean flashes between 25 and 320 days after their brightest point, with the dust of our own galaxy taken out. That worked for 33 of the 36. **24 of the 33 were still blue** (at least 0.8 times as much green as red light), three were in between, and six were red. So most of these are not ordinary supernovae. The numbers are in the csv file.

Red ones are not out of the race. Dust in the galaxy itself makes any flash look redder, and these galaxies have dust, or there would be no glow.

## What they are

I can't tell for each one. A star torn apart by a giant black hole makes a blue flash that stays blue, and a glow. So does a sleepy black hole that starts to feed. And some rare kinds of supernova do it too. The registered flashes that my search found again are a warning here. Only seven of the 36 have a known class: one torn star, two active cores and **four supernovae**, of rare kinds that shine on their gas for a long time or are extremely bright (two SLSN-II, one IIn, one IIL). If the estimated distances are right, the flashes had true brightnesses between about −17.5 and −22, which covers all three.

The other 29 unregistered ones of the 65 are in the csv file: 15 weak cases, where the flash rests on few or noisy measurements, and 14 galaxies whose cores look active all the time.

## What is not proven

- The light curves used here measure the whole galaxy, so they don't show where in it the flash was. I measured four of the 36 on the original ZTF photos (J104820, J105515, J122651 and J162343). There the flash is real and lies within half an arcsecond of the centre.
- None of these flashes has a spectrum from the time it shone, as far as I know.
- "Nothing found" means: not in the Transient Name Server within 3″, not in the papers named above, and no paper found in a web and arXiv search (26 December 2026). Many of these galaxies did send ZTF alerts, whose names are given. Nobody seems to have followed them up.
- I sorted the flashes into clean, weak and active by eye.

If you know of an earlier report, please open an issue and I will credit it.

---

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: ZTF public data releases (SNAD light curve service and IRSA), NEOWISE, Flaires (Necker and others 2025, through VizieR), ALeRCE broker, Transient Name Server, Milliquas, DESI DR1.
