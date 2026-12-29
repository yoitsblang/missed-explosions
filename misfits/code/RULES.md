# MISFITS: strange quasars that DESI's software took for something else
Rules written 29 Dec 2026, 04:46 ET, before the first query for the list.

**Where the idea comes from.** WEE 34 (see quasar_distances): DESI DR1 says "galaxy, z 0.532", its spectrum shows an iron-absorbed quasar at 1.054 (Krogager and others 2015 had it right).
**Who was first.** Jacob West-Roberts (Skydex 1168, 13 Dec 2026) reported five such quasars in DESI DR1. DESI itself knows that its program Redrock misses some quasars (arXiv 2306.06307, 2304.05855) and repairs many of them with two extra programs (QuasarNet, Mg II). I found no search through the whole of DR1 (arXiv, Zenodo, Skydex, 29 Dec 2026).

**Question.** Which bright quasars stand in DESI DR1 as GALAXY or STAR, what are they really, and how far away?

**Selection, fixed now.**
1. desi_dr1.zpix: zcat_primary, spectype GALAXY or STAR, coadd_fiberstatus 0.
2. desi_dr1.photometry: point source (morphtype PSF), Gaia G < 20.0, W1-W2 > 0.6 (Vega), W2 at 10 sigma or more.
3. Not moving: parallax and both proper motions below 4 sigma (Gaia).
**Judging.** Every selected spectrum is drawn and looked at, blind to DESI's redshift. A quasar needs at least TWO features at one redshift (broad emission lines or absorption troughs of known lines). With only one: "probable". The redshift is then checked with SPHEREx (H-alpha or another hydrogen line at the predicted place, 5 sigma or more), which has not been looked at before.
**Known before?** NED (all redshifts), SIMBAD, Milliquas v8, SDSS DR20, DESI's own AGN/QSO catalogue, Skydex. "New" only if none has the right redshift.
**Control.** 60 ordinary DESI quasars of the same brightness, mixed in blind among the spectra I look at: how often do I call the redshift wrong?
**What would make it worthless.** If DESI's own quasar catalogue already has the right redshift for most of them, I say so and only the rest counts.

## Added 29 Dec 2026, 05:33 ET (list made, about half of the spectra fetched, 45 of them seen while building the drawing tool; no redshift written down yet)
- The list: main dark plus the three early programs (sv1, sv2, sv3 dark); main bright is not in it. 8,459 bright quasar-coloured points that DESI's program calls GALAXY or STAR, against about 172,500 with the same cuts that it calls QSO. 4,439 do not move. DESI's own quasar catalogue already holds 3,179 of them, almost always with a redshift both its programs agree on: those are DESI's own repairs and are left out. **1,260 are left, plus 27 where DESI's two programs disagree = 1,287 to judge.**
- Sorted before looking, by rule: (1) no signal (a smooth curve fits with chi2 below 1.05 per point): cannot be judged; (2) DESI's redshift confirmed by Sloan DR20 or by my own quasar fit: only the label is wrong; (3) called STAR; (4) open. Groups 3 and 4 are looked at.
- **A better control than the 60 ordinary quasars:** the open ones that Sloan DR20 has with a clean redshift are mixed in blind. How often do I read the same redshift (within 2 percent in 1+z)?
- Each sheet shows only number, spectrum, my own fits. DESI's, Sloan's and Milliquas' values are not shown.
- More people were first with single objects: J. West-Roberts (Skydex 1168, 1191: eight), pharaouk (Skydex 339). They get credit in the table.

## Added 29 Dec 2026, 05:54 ET: readings finished and frozen, key still closed
- 481 spectra read (421 open ones and 60 ordinary control quasars, shuffled): 368 sure, 75 probable, 19 only a lower limit from a foreground absorber, 19 no answer. File eye_frozen_0555.txt, sha256 29f9288aad3e633d062a1a7e434da9a5317d523e1bfccd31290138d488d516f3.
- **Not perfectly blind:** an early test print had shown me DESI's class and redshift for about 40 of these objects before I read them (DESI's values were mostly wrong). My candidate redshifts from three own methods were printed on each panel, so the readings are "eye plus own program", not eye alone.
- Agreement with Sloan or with the controls means: |dz|/(1+z) below 0.02.
- 0 means "star". A redshift counts as new only if NED, SIMBAD, Milliquas, Sloan DR20 and DESI's quasar catalogue do not have it within the same 0.02.

## Added 29 Dec 2026, 05:56 ET: key opened; the infrared test fixed before any infrared spectrum of these objects is read
- Result of the blind test: 60 of 60 ordinary quasars read right (all marked sure).
- Infrared test (SPHEREx single exposures, reader lens/spx.py, line fit lens/zq.py unchanged): smooth curve plus hydrogen, helium and [O III] lines at MY redshift, free to move by 0.02 in ln(1+z).
  - **Passed:** H-alpha (0.2 < z < 3.4) at 5 sigma or more. **Against:** H-alpha below 2 sigma where the errors would have allowed 5 sigma for an ordinary quasar line (rest width 250 A or more). Everything else: no decision.
  - **False alarms:** the same test on the same spectra with the redshift of another object from the list (moved by more than 0.06). The share that passes there is printed next to the result.
  - A free search over 0.3 < z < 4.2 is also run: how often does its best redshift agree with my reading within 0.03?
- Order: the strangest ones first, then by brightness. All redshifts marked sure or probable that nobody else has right (258).

## Added 29 Dec 2026, 06:01 ET, after the first four infrared spectra (31, 131, 187, 271)
- The free search is changed: one quasar pattern (H-alpha 1, H-beta with [O III] 0.40, H-gamma 0.12, He I with P-gamma 0.15, P-beta 0.05, P-alpha 0.12) with a single strength, 0.2 < z < 4.4, instead of lines that are all free (those could not tell redshifts apart). The fixed test (H-alpha at my redshift, 5 sigma) stays as it was.
- First result against me: number 131, marked sure at 1.606, has no H-alpha there. It stays in the count as a miss.
- Credit corrected: Jacob West-Roberts (Skydex 1168) scanned ALL public DESI DR1 spectra for the brightest failures (signal to noise 20 and more) and published five; three more in Skydex 1191. One of them, DESI 39633039935932535 (z 1.56 +- 0.03 there), was read blind by me at 1.58.

## Added 29 Dec 2026, 06:39 ET: a check that was missing, and two more misses
- WISE and 2MASS colours and the sodium and calcium lines of cool stars are now compared for every entry. Real quasars at these distances are red between 3.4 and 4.6 micrometres; stars are not.
- Number 250 (probable, 1.52) is wrong: it is a red dwarf star with a quasar at 2.25 beside or behind it (Lyman alpha 3950, Si IV 4550, C IV 5030). Number 60 (probable, 1.51) is a red dwarf only. Both stay in the count as misses. Numbers 13 and 233 also have a star in the same light, but their quasar lines stand.
- One entry with redshift 0 (309, "star") had slipped into the count of quasars and is taken out.
- Gaia's own rough redshifts are now counted like every other source: where Gaia is within the same 0.02, the entry is no longer called "nobody".

## Added 29 Dec 2026, 06:59 ET: two kinds of light where the infrared test cannot speak against
- 756 (a star in the same light) and 390 have H-alpha below 2 sigma, so by the frozen rule they count as "against". They stay in that count.
- What I think of them: 756 is diluted by the star. 390 and 61 have no broad lines at all: flat radio sources (NVSS 30 and 8 mJy) inside the Fermi sources 4FGL J1234.7-0434 and J1019.7+0511, listed as jets of uncertain type without a distance. A jet drowns the hydrogen line. Their redshift is the one of the galaxy in the light (Mg II, Fe II, Ca K absorption, [O II] glow), so for the jet itself it is a lower limit if that galaxy is in front. Marked in the table as "gamma-ray jet".
- 57, 219 and 431 (all "probable", and Milliquas says something else) passed: 5.3, 7.5 and 8.4 sigma.

## Added 29 Dec 2026, 08:48 ET: Gaia DR4
Asked for J1354+3148, J1110+3428, J2243-1045, J0712+3142, J0304-6020, J1040+6711, J2309-1512, J2331-0836: one source each at the place (J2331-0836 has a star 4.9 arcsec away), no proper motion above 0.05 mas/yr, RUWE 0.97 to 1.05, double peaks in 0 or 1 percent of the scans.

## Added 29 Dec 2026, 10:41 ET: infrared test complete, wrong readings corrected
- The queue is finished. Frozen test: 160 passed, 113 undecided, 5 against (after taking out the wrong readings); 2 of 1,100 wrong distances passed.
- Not part of the frozen rule, looked at afterwards: every object where the free infrared search found another distance (3 percent or more away) with 4.4 sigma or more, and the ones that spoke against. I put both distances on the visible spectrum and looked. Wrong readings, now replaced by the infrared value: 108 (1.78, now 3.147, 17 sigma), 106 (3.27, now 2.498, 9.8), 37 (1.94, now 2.11, 8.8), 654 (2.05, now 2.387, 6.6), 444 (2.40, now 2.587, 7.8), 73 (0.88, now 3.25, 3.9 and the Lyman alpha edge), 137 (1.57, now 1.657, 6.0). All but 137 had been marked "probable".
- 424: my blind reading was 1.65. I had replaced it by Sloan's 0.136. Wrong: infrared hydrogen at 1.704 (6.8 sigma), Gaia's rough value 1.683. Sloan and Milliquas are wrong there.
- 139 stays at 2.465: Lyman alpha, C IV, C III] and Mg II fit, and the infrared data have a hole exactly at H-alpha.
- 59 (1.70) stays "against" by the rule, although C IV, C III] and Mg II stand at 1.71.
- 654: broad gaps of C IV (4520 to 4645 A) and N V at the same speed, 36,000 to 44,000 km/s.
