# WRONG DISTANCES: which published quasar distances are not true?
Written 28 December 2026, 20:25 ET, before one spectrum of this list was fetched.

## Why
Quasars are the milestones of the universe. Maps of dark matter, the Hubble constant from lenses, the search for changes in the laws of nature: all of it uses lists of quasars with a distance (redshift). A redshift is read from one or two lines in a spectrum. If a line is mistaken for another one, the quasar is put billions of light-years away from its true place, and the mistake is copied from list to list. Tonight two such slips turned up by accident in lens papers (J0339-6121, J0544-5922).
NASA's SPHEREx has now photographed the whole sky in 102 infrared colours. There the strongest hydrogen line (H-alpha) of nearly every quasar can be seen, and helium and more hydrogen beside it. That is a second, independent reading for all of them at once.

## Who did what before
- Milliquas (Flesch 2023, VizieR VII/294): the list that is checked here. Quaia (Storey-Fisher and others 2024, J/ApJ/964/69): rough distances from Gaia and WISE colours, used here only to choose suspects.
- SPHEREx and quasars: "Three hundred quasars from the Couch" (arXiv 2603.10135), a mean spectrum (2607.10282), "Hidden Monsters" (2605.06791). I found no check of published redshifts with SPHEREx (Zenodo, arXiv, Skydex, 28 December 2026).

## The two lists (list.json, fixed seed, sel.py)
- **A, fair sample:** up to 500 bright quasars from Milliquas with a spectroscopic redshift of 0.25 or more, evenly spread in distance, chosen by chance. From these comes the share of wrong distances, and a picture: one row per quasar, nothing smoothed between rows.
- **B, suspects:** quasars whose published redshift and Quaia's rough one clash strongly (more than 0.15 in ln(1+z) and more than four errors).

## The rule
Program spx.py and zq.py unchanged (tested blind on 48 single quasars, 30 and 77 lenses: all 42 with a lead of 21 or more right).
- **SPHEREx has an answer** = lead 21 or more, gain 60 or more, and H-alpha among the lines when it is in range (redshift up to 6.5).
- **Clash** = the answer differs from the published redshift by more than 0.03 in ln(1+z).
- Every clash is then looked at by eye in the spectrum, and all public spectra are searched (SDSS, DESI, NED, papers). **"Wrong in the catalogue"** may be said only if at least two lines fit the new value, the old value has no line where H-alpha must be, and no blend with a neighbour within 6 arcseconds explains it.
- The share of clashes in A where SPHEREx itself turns out to be wrong is reported in the same way.

## First count, 28 December 2026, 21:27 ET (620 of 754 measured, rule as frozen)
A (fair sample): 374 measured, 137 with an answer, 135 agree, 2 clash. B (suspects): 245 measured, 116 with an answer, 70 agree with the published value (there the rough Quaia value was wrong), 46 clash.

## Second test, "the race", written 21:28 ET before it was run on any suspect
For suspects without an answer by the strict rule there are only two values to compare: the published one and Quaia's.
- W = (gain of the best model within 0.03 in ln(1+z) of the other value) minus (gain within 0.01 of the published value).
- Threshold from set A only: every quasar of A races against ten false "other values" taken by chance from the list B (more than 0.15 away). X = the value that W passes in fewer than 1 of 1,000 such races, times 1.25.
- W above X: "the other value wins". W below -X (threshold the same way from A, published value against false ones is the normal case, so here simply W < -21): "the published value wins". In between: no answer.
- The race may say only which of the two is better. It counts as "wrong in the catalogue, second class".
- **Change, 21:29 ET, still before any suspect was raced:** the first calibration (386 quasars, 3,860 races) had three odd cases: 3C 454.3 with only 9 data points, PKS 0610-436 whose published value is right but shifted by a hair (so it fell out of the narrow window), QBQS J0257-3126 with a glitch at the edge of a detector. New: at least 100 data points, and the SAME window (0.03) for both values. Threshold again from the A races, 1 in 1,000, times 1.25.
- The two clashes in A by eye: both are mistakes of my program, not of the catalogue (HS 0929+3156: a single point; QBQS J0257-3126: detector edge). So the program is wrong in about 2 of 137. The catalogue is right in all 137.
- **Threshold frozen 21:30 ET: X = 27.4** (3,340 races of 334 healthy quasars; 1 in 1,000 passes 21.9; times 1.25).

## Faint control group, written 28 December 2026, 22:09 ET, before one spectrum of it was fetched
The threshold 27.4 comes from bright quasars (set A). The second suspect list (B2, Gaia 18.4 to 19.05) is fainter. So a faint control group C is drawn by chance (fixed seed 7): 120 quasars from the same not-Sloan sources and the same brightness as B2 where the published value and Quaia's rough one AGREE (within 0.05 in ln(1+z)). Each races against ten false values taken from the B2 list (more than 0.15 away).
- If none or one of the ~1,200 races passes 27.4, the threshold holds for the faint list.
- If more pass, the threshold for the faint list becomes the value that 1 in 1,000 passes times 1.25, and the list is counted again.

## Results, 28 December 2026, 22:21 ET
- **Faint control group C** (120 healthy quasars, 1,200 races): none passes 27.4, the highest is 6.2. The threshold holds for the faint list.
- **Race, both lists:** 260 suspects: the other value wins. 200: the published value wins. 159: no answer.
- **By eye:** all 260 spectra looked at. Second check by numbers (hasn.py): H-alpha at the new place has a median strength of 10.9 sigma, at the published place -0.1. "Proven" = race won AND (H-alpha at the new place at 5 sigma or more and no doubt by eye, OR a real spectrum agrees). "Likely" = race won only. This split was made after the look; it can only take names away from the proven list.
- **Real spectra** (asked after the race was finished): Sloan DR20 has 83 of the 260: 82 agree with my value; for one (Q 0110-361) the published value is wrong as well, but the right one is Sloan's 2.030, not mine (2.954). DESI DR1 has 31: 30 agree, one (WEE 34) has a third value.
- **Weak point found this way:** the race looks only near Gaia's rough value. If that is off by more than 3 percent, the race wins but the new value is not exact.

## Third step, the free search, written 22:21 ET before it was run on the whole list (I had seen it on 19 quasars where DESI or Sloan have a third value)
- For every suspect the best value over ALL redshifts is taken. W_free = its gain minus the gain of the best model within 0.03 of the published value.
- Threshold: the same number for the healthy quasars of A and C (best value more than 0.03 away from the published one minus the published one); the highest of them (known program mistakes left out: HS 0929+3156, QBQS J0257-3126), times 1.25, but at least 27.4.
- It is used for two things: (1) a better number for the new distance of the 260, (2) suspects without an answer where W_free passes: these become "wrong" too, if H-alpha is seen at 5 sigma or more.
- Test: the Sloan DR20 and DESI spectra of all suspects.

## Result of the free search, 28 December 2026, 22:23 ET
- 510 healthy quasars: the highest false value is 41.3, so the threshold is 51.6. No healthy quasar passes it.
- 178 suspects pass (without any help from Gaia's rough value). 177 of them had already won the race, one is new (LAMOST J110643.71+040530.0: 1.83 published, 1.310 measured, DESI 1.315).
- Real spectra from Sloan DR20 or DESI DR1 exist for 69 of the 178: 68 agree. The odd one is WEE 34 (published 2.32, SPHEREx 1.054 with H-alpha at 17 sigma, DESI's program 0.532).
- Q 0110-361, where the race gave the wrong new value, comes out right here: 2.026 (Sloan 2.030).
- So: where the free search passes, its value is used. Otherwise the value of the race.

(The last three times were first written down wrongly, by guess, up to 25 minutes too late. They are corrected here from the clock times of the files: free search written 22:21:34, finished 22:22:24.)

## Second look at who knew it before, 29 December 2026, 04:35 ET
- NED asked again through its new interface, with all redshifts it holds, not only the preferred one. New: WEE 34 stands there with 1.10 from Krogager and others 2015 (HAQ 1114+1330, broad absorption line quasar). The first search saw only the preferred value.
- SIMBAD asked for the first time (I had forgotten it). It shows Gaia DR3's automatic redshift for many of them: right for 68 of the 124 without a normal spectrum. One more (LAMOST J011410.95+411917.8) has a right value from 2015. So 125 became 124, and the page says so.
- NED's preferred value is wrong for 203 of the 240, SIMBAD's for 95.
