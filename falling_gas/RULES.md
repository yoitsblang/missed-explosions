# INFALL: how often do we see gas falling into a black hole?
Rules written 29 Dec 2026, 06:35 ET, before any spectrum of this search is fetched (40 test spectra were downloaded to time the service, none was looked at).

**Where the idea comes from.** Quasar J224300.09-104544.1 (number 463 of the MISFITS): its own galaxy gas ([O II], [Ne III]) stands at z 0.9955, but Al III, Mg II, He I 3889 and 3188 and hydrogen absorb at z 1.009, that is 2,000 km/s on the red side. Gas between us and the light that moves away from us moves toward the black hole.

**Who was first.** Hall and others 2013 (arXiv 1306.2680): 17 quasars with redshifted broad absorption in C IV, about 1 in 1,000 absorbed quasars. Shi and others 2016 (1608.05487): J1125+0029, Balmer lines and He I. Zhou and others 2019 (Nature 573, 83; 1909.07582): eight quasars with fast inflow in hydrogen and helium. A September 2026 paper (2609.25224): 15 quasars with Balmer absorption in DESI DR1, closer than z 0.5 because it needs H-alpha. BALNet (2511.01344) lists absorption troughs with positive speed in Sloan DR16. I found no search for falling gas in DESI beyond z 0.5 (arXiv through web search, Zenodo, Skydex, 29 Dec 2026).

**Question.** Among bright DESI quasars with 0.35 < z < 1.6: how many show hydrogen or helium absorption that is shifted to the red against the narrow gas of their own galaxy, and how many show it shifted to the blue (blown outward)? The ratio of the two is the result.

**Why hydrogen and helium.** Magnesium absorption also comes from ordinary galaxies near the quasar. Hydrogen in its second level and helium in its long-lived level exist only close to a strong source of light. So Mg II alone does not count.

**Sample.** DESI DR1, spectype QSO, primary, 0.35 < z < 1.6, from the public service SPARCL; bright ones first (signal to noise near 3,000 A rest at least 8 per point after rebinning to 100 km/s; fixed before looking).
**Zero point.** Narrow [O III] 5008, else [O II] 3728, at 6 sigma or more. No narrow line: not counted.
**Absorption test.** Each spectrum is divided by a smooth quasar model made from the other quasars (components learned from the whole sample, absorbed points left out). Then one common speed v and width s is searched, -8,000 < v < 8,000 km/s, width 200 to 3,000 km/s, for these lines: Mg II 2796/2803, He I 3889 and 3188, H-beta, H-gamma, H-delta.
**Counts as found:** Mg II at 5 sigma or more AND the helium and hydrogen lines together at 5 sigma or more at the same speed, |v| > 300 km/s from zero with the error of the zero point included, and it survives a look by eye. Looking is done on a sheet where the sign of the speed is hidden (half of the spectra are mirrored in speed).
**Controls.** (1) The same search with false line places (all lab wavelengths of helium and hydrogen moved by 1 to 3 percent): how many pass? (2) Fake absorbers of known speed put into real spectra: how many are found, equally on both sides? The ratio is corrected for that. (3) Known cases that DESI observed must come back.
**What would make it worthless.** If more than one in five passes with false line places, or if red and blue fakes are found at very different rates that I cannot correct.
**Limits.** A shift to the red can also come from turning gas (Hall and others discuss it). "Falling" is the simplest reading, not a proof for a single object.

## 29 Dec 2026, 06:44 ET: the first version of the test failed its own control
- Tried on the first 1,200 quasars (brighter than 18): 205 "found", but 90 to 160 also "found" with false line places. By my own rule that is worthless. The reason: at this signal strength the small differences between every quasar and the common model count as many sigma.
- **Second version, fixed before it is run:** (a) magnesium first: a trough of at least 8 sigma and at least 10 percent deep, |v| > 300 km/s, seven widths from 330 to 3,000 km/s. This fixes speed and width. (b) Then helium (3889 + 0.35 x 3188) and hydrogen (H-beta, 0.5 x H-gamma, 0.3 x H-delta) are measured at exactly this speed and width, with a straight baseline of their own. (c) The noise is taken from the same quasar: the same measurement at 60 false places (all wavelengths moved by 1 to 3.5 percent). The result counts in units of that scatter. Limit: 5, and higher than all 60 false places.
- Control: 20 other false places (3.8 to 6 percent) are treated as if they were real. The share that passes is the false alarm rate.

## 29 Dec 2026, 06:46 ET: second version tried on the first 1,800 quasars, third version frozen
- Second version on the 1,800 brightest: 464 magnesium troughs, 26 pass (12 red, 14 blue), false alarms 1.1 percent (103 of 9,280 false places; about 5 of 464 expected).
- Weak spot that my false places cannot see: magnesium and hydrogen glow with similar profiles. If that glow is lopsided compared with the common model, both show a shallow "trough" at the same speed. Most red ones are of this kind (hydrogen only, magnesium depth 10 to 11 percent). Helium 3889 has no strong glow of its own, so it is the honest witness.
- **Third version, frozen:** magnesium depth at least 15 percent; helium at least 5 by itself, or hydrogen at least 5 together with helium at least 2.5; higher than all 60 false places; everything else as before.
- **The 1,800 quasars used for this tuning do not count.** The result comes only from the others: brighter than magnitude 19 in red light (r), about 30,000.
- By eye: every one that passes is drawn next to an equal number of false-place passes and troughs that failed, in random order, half of them mirrored in speed, without labels. I decide "real absorption at one speed" yes or no before the key is opened.

## 29 Dec 2026, 10:28 ET: the count, the blind reading and the result
- **Machine count, third version, 19,040 quasars with a zero point and enough light** (of 30,222 tried): 2,131 magnesium troughs, 1,566 to the blue, 565 to the red. 63 pass the full rule: 62 blue, 1 red. False places: 435 of 42,620 pass (1.0 percent).
- **Fakes** (magnesium 35 percent deep, helium 12, hydrogen 6; speeds 600 to 5,000 km/s): found again 199 of 765 on the red side (26 percent) and 219 of 757 on the blue side (29 percent). So the method sees both directions nearly equally well.
- **Blind reading:** 189 panels, 63 passes, 63 false places, 63 troughs that had failed, half of them mirrored. Answers saved before the key was opened. Real passes kept: 58 of 63. False places kept: 1 of 63. Failed ones that I would have kept: 7 of 63 (all blue; they do not count).
- **Kept: 57 blue, 1 red.**
- **After the key was open, for all 58 alike:** the speed of the helium line itself, not of the magnesium template. The single red one, J045206.35-052254.7, has its helium at -18 and +37 km/s: at rest. The magnesium doublet had pulled the template to +345. Of the blue ones, 54 have helium faster than 300 km/s, 3 are at rest too.
- **Result: 54 blown out, 4 at rest, 0 falling in.** The two helium lines agree within 250 km/s in most cases (they are fitted separately), which speaks for real gas.
- **What that means in numbers:** corrected for what the method misses, about 1 percent of such quasars show helium blown out. For falling helium the count is zero, so with 95 percent confidence fewer than 1 in 1,650. Blown out is at least 16 times as common.
- **Correction to my first note:** arXiv 2609.25224 is about one quasar, J115724.80-000455.6 at z 0.287 (Ji, Walton and others). I had described it as a list of 15.
- 4 of the 58 were known as helium quasars before (Liu and others 2015).
