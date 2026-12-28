# ONE SKY: does the universe expand equally fast in every direction, seen with a single telescope?

Written 28 December 2026, 12:16 ET. At this moment not one light curve for this test is on disk (ESA's archive is down). Nothing below may be changed after the first look at directions, except clear mistakes, and those must be listed here.

## Sample
- Type Ia supernovae: (K) classified in the official register, 2014 to January 2020, plain "SN Ia" or "91T-like"; (O) Open Supernova Catalog types used in cls/typed_z.json; (N) the new types of this project (register_types.csv and types.csv), type Ia, not marked doubtful.
- A Gaia DR4 source within 0.6" of the place.
- Redshift: register or NED for K and O. For N only if the galaxy has a measured redshift (never the redshift from Gaia's own spectrum). Turned into the frame of the cosmic background (Planck: 369.8 km/s towards l 264.0, b 48.3). Used: 0.02 < z < 0.10. Main result: K + O + N together. Also shown: K + O alone.
- Milky Way dust E(B-V) < 0.25 (SFD scaled by 0.86, law R_V 3.1).

## Brightness
- Gaia G, BP and RP per visit, only from Gaia. Visits of one day averaged. The steady light at the place (visits more than 100 days before or 400 days after the peak) is taken off if there are any.
- SALT3 fit (sncosmo), with priors: x1 0 +- 1, colour 0 +- 0.1. Start for the date: the register's discovery date. Needed: at least 2 separate nights between -15 and +50 days, at least one between -10 and +25 days, signal over noise at least 5.
- Distance: mB + a x1 - b c - M. a, b, M and the leftover scatter are fitted without looking at directions. Outliers: more than 3.5 times the scatter, by one round of clipping, are left out.
- Cuts may be changed only while the directions are still unseen, and only to make the scatter smaller.

## The question
Leftover in distance = constant + D.n (n = direction) + effect of a common stream V.n (2.17 V / cz). V has a prior of 0 +- 150 km/s in each axis (what the standard picture expects at this depth). Error of each supernova: fit error, scatter, 250 km/s of own motion.
- **Main number:** the size of D along the direction of each published claim, and D free in all directions.
- Published claims, in magnitudes: 0.087 +- 0.019 towards l 127, b 10 (Cosmicflows-4, Stiskalek and others 2025); 0.063 +- 0.016 towards l 142, b 52 (Boubel and others 2025); 0.049 +- 0.013 towards l 135, b -49 (Pantheon+, Stiskalek and others 2025). Which sign means "faster" has to be settled from the papers before the first look.
- **Supported:** more than 3 errors away from zero and within 2 of the claim. **Contradicted:** within 2 errors of zero and more than 3 (both errors together) below the claim. Anything else: **no decision**, and that is what gets written.
- D free: chance that directions shuffled among the supernovae give a D as big, 10,000 shuffles. Below 0.3% = a signal worth writing about; above 5% = nothing there, with the upper limit (95%).

## Checks that must pass before the answer counts
1. Hide a fake 4.1% dipole in shuffled data, 300 times, in random directions: the program must give it back within 20% on average, and with honest errors (68% within one error, allowed 58 to 78%).
2. North and south of the equator separately, near and far (z below and above 0.045), bright and faint, much and little dust: D from the halves must agree within 2.5 errors.
3. The same with the sky turned to the Earth's equator and to Gaia's scanning (ecliptic) axis: if the strongest direction sits within 15 degrees of one of these, suspect the instrument.
4. Same test on other redshift limits (0.015, 0.025, 0.03). Only shown, not used for the verdict.

## Known weak points, written before
- Most classified supernovae come from northern surveys, so "K" was picked by other telescopes. That can put faint ones in only one half of the sky. The brightness itself is always Gaia's.
- Gaia comes by only every month or so. Many supernovae will have two or three nights. That makes the scatter larger than in normal cosmology samples (expected 0.25 to 0.4 instead of 0.15).
- Expected error for one direction with 600 to 900 usable: about 1%. The claim of 4.1% can be tested, the one of 2.3% only roughly.

## Sign, settled 28 December 2026, 12:17 ET, still without any data
In all three papers the arrow (l, b) points to where the zero point of the brightness is shifted to larger numbers: at the same redshift the objects there look FAINTER. (Stiskalek and others: "M_SN + Delta_ZP . r", Boubel and others: "a positive shift in M(w)".) A stream of galaxies towards l about 300 does the same thing, which fits their own remark about a left-over stream. So a claim is confirmed only if D.n along its arrow is POSITIVE. Whether one calls that "faster" or "slower" is a matter of wording that I leave to the papers; the test is about the brightness.

## What was settled while the directions were still unseen, 14:12 ET, 28 December 2026
Not one direction has been printed, plotted or fitted up to here. Everything below was chosen by the scatter alone.
- *Where the light curves come from:* ESA's archive stayed down. ESA's file server works; the visits of each supernova were read out of the bulk files (the same data).
- *More supernovae:* 87 of the Open Supernova Catalog that had no redshift in my old table (place and redshift from NED), and six of this project's own finds. No direction was looked at for the choice.
- *Redshift:* where NED has a measured galaxy within 30" that agrees with the register within 0.012, the galaxy's value is used.
- *Date of the peak:* where the public ZTF alerts have at least 5 points, they fix the date, the speed (x1) and give a prior for the colour. The brightness itself is always Gaia's. With a ZTF date one Gaia night is enough.
- *Light of the galaxy:* steady light at the place is taken off, and its jumps from visit to visit count as error. In BP and RP an unknown steady extra light of up to 600 (RP) and 360 (BP) flux units (magnitude 18.1 and 18.6) is left free. Tried: 80, 250, 600 units; 600 gave the smallest expected error (0.0287, 0.0292, 0.0285).
- *Cuts:* fit error below 0.45, chi2 per point below 8, a visit between -10 and +35 days, |x1| below 3, |colour| below 0.4, steady light no brighter than the supernova.
- *Zero points:* one own step for those with only two nights and no ZTF date, and a straight slope with redshift (surveys see the bright ones far out). Both are left free in the direction fit too. The leftover scatter is fitted for four kinds on its own (well dated or not, galaxy redshift or not).
- *Result of that:* 390 supernovae, alpha 0.12, beta 2.5, leftover scatter 0.17 (well dated, good redshift), 0.54 (two nights only, good redshift), 0.33 and 0.32 (rough redshift). Expected error 0.0285 magnitudes on each axis.
- *Main number, made exact:* the size of one pattern A x cos(angle to the claimed arrow), fitted together with the zero point, the step, the slope and the stream. The value along the arrow from the fit with three free axes is shown next to it.
- *Honest forecast:* with this error the Cosmicflows-4 claim (0.087) stands 3 of our errors away from zero, the other two about 2. So "supported" is possible for the first one only, and "contradicted" (3 joined errors below the claim) can hardly be reached for any. The most likely outcome is an upper limit.

## Changes after that, still without having looked at any direction, 14:24 ET, 28 December 2026
- *First run of the hidden-dipole check failed on one point:* the errors came out too large (81 to 86% within one error, allowed 58 to 78). Reason: the made-up skies held no common stream of galaxies while the fit allows for one. Now every made-up sky gets a random stream of 150 km/s per axis. New run: hidden 0, 0.049 and 0.087 came back as 0.000, 0.049 and 0.088, with 68, 69 and 71% within one error. Passed.
- *More dates:* 43 supernovae get their peak date, speed and colour prior from the public Pantheon+ table, 36 more from public light curves in the Open Supernova Catalog (Pan-STARRS, Lick, Swift, Las Cumbres and others), fitted with the same model. Where both exist (34) the dates agree with a spread of 0.5 days. Brightness is still only Gaia's. Each of the two groups gets its own free zero point.
- *More redshifts:* galaxies within 30" from DESI DR1 and SDSS DR17, same rule as for NED (agree with the register within 0.012).
- *A mistake removed:* the cut still asked for two Gaia nights from supernovae with a known date, against the rule above. Now one night is enough for them.
- *Result:* 416 supernovae, leftover scatter 0.18 (well dated, good redshift, 167 of them), 0.54 (two nights, no date, 132), 0.36 and 0.31 (rough redshift). With the stream left free the error along the three arrows is 0.043, 0.038 and 0.038 magnitudes.
- *What that means, written before the look:* the three claims stand only 2.0, 1.6 and 1.3 of these errors away from zero. "Contradicted" cannot be reached for any of them. "Supported" would need a dipole bigger than claimed. The expected answer is "no decision" plus an upper limit. The free fit with 10,000 shuffles is the part that could still surprise.
- The one look: dip.py p600 real, straight after this line.

## The result, 14:24 ET, 28 December 2026, one look
- Along the arrow of Cosmicflows-4: +0.048 +- 0.043 (claim 0.087 +- 0.019). Boubel: +0.015 +- 0.038 (claim 0.063 +- 0.016). Pantheon+: +0.031 +- 0.038 (claim 0.049 +- 0.013). **By the rule: no decision, three times.**
- Free in all directions: 0.052 magnitudes towards l 115, b -7. Shuffled skies are at least as lopsided in 40% of 10,000 cases: nothing there. Upper limit (95%) for a lopsidedness in any direction: 0.10 magnitudes, 4.5% in the speed.
- Halves (north and south, near and far, bright and faint, little and much dust, two nights and well dated) agree: chi2 0.1 to 2.2 for 3, limit 10.4. The free direction is 35 degrees from the Earth's pole and 41 from the ecliptic pole: no sign of the instrument.
- The free direction happens to lie 21 degrees from the Cosmicflows-4 arrow. That was not a test fixed before, and with a strength that shuffled skies reach 40% of the time it means nothing.
