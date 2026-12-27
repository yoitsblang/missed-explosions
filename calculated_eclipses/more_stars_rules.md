# E4 The rest of the list, and very long orbits: rules (27 December 2026, 08:59 ET)

**What is known already when this is written.** All 9,034 stars of E1's list with ZTF light curves have been run through E1's unchanged rule (ana.py, fin.py): 94 stars repeat, 78 old, 13 new (2 were counted twice). Shifted windows give 6.6 in the whole list. The alerts of missing light (ALeRCE) of the 13 new stars have been looked at. The alerts of the 493 one-orbit candidates are being downloaded and have NOT been looked at.

**Question 1: which of the 493 one-orbit candidates darken in a second orbit?** (About 436 of them are chance, so perhaps 60 are real.)
1. Alerts count if: missing light (isdiffpos = -1), error of the alert 0.12 mag or less, within 1.5 arcseconds of the reference star, and the night is not already in the ZTF light curve used in E1.
2. They are added to the star's low nights; then E1's rule for a repeat (function kind in fin.py: two orbits, period within 4 errors of Gaia's, both inside the windows) decides. No new freedom.
3. Star left out if it has more than 3 missing-light alerts outside the windows (variable star).
4. Control: the same with all alert times moved by 12 fixed parts of the period (0.12 to 0.88 as in fin.py). The mean is the number expected by chance. Reported whatever it is.
5. Depths of the two orbits must agree within a factor 2.5 in the same colour, if the same colour exists.

**Question 2: grades.** A: three or more orbits, or two orbits with at least two colours or two nights in each. B: two orbits, single pictures. Everything else is not listed.

**Question 3: dates.** For A and B: next eclipses until the end of 2028 with error, frozen in a new file. Scored with score2.py.

**Earlier reports:** Snowstar38 (state of 27 December 2026), VSX, Kostov 2025, Zenodo index, GitHub issues, a list made by a second AI (Gemini).

---
# E5 A second look with TESS at the one-orbit candidates: rules (27 December 2026, 09:09 ET, before any TESS picture of these stars was opened)

**Known already:** two of the 13 new stars of E4 were looked at in TESS a few minutes ago. 4605162414082930944 shows its eclipse at MJD 60332.12 (calculated 60331.93 +- 0.41), 26 times the noise, and the light is missing on the star itself. 1349593696384699904 shows a dip at 60459.6 (calculated 60460.25 +- 0.56), 7 to 8 times the noise, beside a much brighter star. The method below was tried on these two only.

**Question:** which of the 493 stars with a dimming in ZTF in one single orbit show it again in a TESS month?
1. Calculated times: middle of the low nights in the window + n periods. Window: 2 x n x (Gaia's error of the period) + half the calculated length + 0.2 days, either way. Windows wider than 10 days either way are not used. Sectors in which at least 30 % of the window was observed, the narrowest windows first, 4 per star at most.
2. Light: TESScut, 11 x 11 pixels, means over 2 hours, circle of 1.6 pixels; the other pixels (further than 2.6 pixels) are the model for stray light and pointing, 6 components, plus a straight line per orbit of the satellite; points that lie low are left out of the fit.
3. Dip: box of 0.5, 1 or 1.5 times the calculated length; its mean against the scatter of all boxes of the same length in the same light curve. At least 3 bins of light on both sides within a day.
4. Threshold: the value that boxes OUTSIDE the calculated windows, all stars together, reach so rarely that one false hit is expected in all windows.
5. The same dip must not be there at other places of the cutout (four places, 3 pixels away: less than half of the star's value).
6. Depth: between 0.4 and 2.5 times the ZTF depth, for the star's own light (from its TESS magnitude, 75 % of the light in the circle).
7. Reported: hits, expected false hits, and how many stars had a fair chance (noise good enough for the ZTF depth at 5 sigma, window fully covered) and showed nothing. Those are then probably chance events and are named as such.

**Correction, 09:12 ET, before any result of E5 was looked at.** The heading says no TESS picture of these stars was opened. That is wrong for part of them: E1 had already looked for a second eclipse in TESS for 242 of the 493 stars (one.py, simpler light curves, periods known to better than 4 days), and 13 of them are published since 26 December with their TESS eclipse. The plan of E5 has 157 windows for 99 stars; 77 of these stars are among E1's 242, 22 are not. So the three groups are reported apart: (a) the 13 published ones = test whether the method finds what is known; (b) the other stars of E1's 242 = second search with cleaner light, less independent; (c) 22 stars never looked at. The threshold rule stays as it is.

**Results of question 1 and E5, written 09:19 ET.** Alerts: 20 stars repeat, 6.7 expected from shifted dates; grade A 3 (one of them already public since 26 December), expected 0.0. Light curves of the rest of the list: grade A 4, expected 0.25; grade B 6, expected 2.7. TESS (E5): threshold 3.0; every hit lies above 22 times the noise, the next value is 7.7 and fails the depth rule; 12 of the 13 known ones come back; new second orbits for 6 stars of group b (and once more for one that Snowstar38 already has); six other events are seen by TESS on the same day as by ZTF (real, but one orbit only).

# E5b TESS as judge over the grade B stars: rules (09:19 ET, before the light of these calculated times was looked at)
Grade B stars (two orbits, single pictures) now have a period 10 to 50 times sharper than Gaia's. So TESS can decide.
1. All grade B stars of question 1 and of the light curves. Calculated times from the two orbits, window 2 x n x error + half the length + 0.2 days; sectors with at least 60 % of the window observed.
2. Same light, same boxes, threshold 5 (above the 3.0 of E5, because all real ones were far higher), depth between 0.25 and 2.5 times ZTF, not at other places.
3. **Seen:** the star moves to grade A. **Not seen** although the noise would have shown a quarter of the ZTF depth at 5 sigma: the star is dropped as chance. **No good TESS light:** stays grade B.
4. Control: the same windows moved by 3 to 8 days inside the same sector.

**Result of E5b, written 09:35 ET.** Only 7 of the 22 grade B stars had a usable TESS window. Dropped as chance (good light, nothing there): 1075468267710063744 (5 windows), 558501368034354176, 2331307290491646848. 5702891905305530368 seen twice (public since 26 December). 117851432997875584 seen, but at the same date as the ZTF dimming: the event is real, a second orbit is NOT shown, so it stays B although rule 3 would lift it. 15 stars without a window stay B.

**Stars with a second orbit, not on our pages yet (12):** 4605162414082930944, 1349593696384699904, 180631313562035840, 2051159252524205312, 527837878522460160, 4188121776841496704, 1994228327145665280, 1089815794942005376, 3559883269628596736, 542705509111001344 (Sigurdsson's list first), 1704665205455062400 and 4314937317737007872 (one eclipse each in Snowstar38's files first). 1643654267301464320 is Snowstar38's, confirmed there. Fits: e4/final.json.

**Catalogue fault, found 09:35 ET.** The VizieR mirror often answers with a database fault that my readers (e4_vsx.py, vsx.py, v2/web.py) took for "not listed". So "in none of the lists" was not proven for any star checked with them. Repeated for all 165 stars in VSX through NASA HEASARC (15 arcseconds, stops when its two control objects are missing): all answered; the 90 public stars have no VSX entry that the page and its corrections do not name already; the 12 new ones have none. New: 407350576849883392 (grade B) is in VSX as eclipsing, 15.57 days. **Still open: Kostov 2025, Chen 2020, Gaia's eclipsing list, TIC (recheck.py is running, the server is slow). Nothing new goes on a page as "no earlier report" before that is done.**

**1994228327145665280 (TIC 345419691), candidate for a second three-star system.** 2020: at least 1.13 days dark by 0.25 to 0.28 mag, flat. 2024 (TESS): 14 %, lopsided, half depth from 60404.386 to 60405.491. August 2023: normal light 0.6 days after the calculated middle, where the 2024 shape says 0.12 to 0.14 mag. No single period with that shape fits (cost 1,688 against 1,779 for no eclipse at all). A third star is the obvious reason, but not proven: only two dips are seen, TESS shows no short eclipses in 3 months, and a period error or a wrong 2020 shape has only been tested with the 2024 shape. Not named in arXiv 2610.31200, 2605.20080, 2510.04565, 2403.12041, 2309.01639, nor on GitHub or Zenodo. Its dates in e4/final.json assume one clock and must NOT be used as a forecast. Next: ASAS-SN and Gaia DR4 light near the other passages.

**Catalogue re-check finished, 10:39 ET.** recheck.py: 165 stars, 1,155 answers, none missing, the Gaia DR3 control found every time. VSX agrees with HEASARC. In Kostov 2025 table 2 (900,000 unvetted TESS stars, no dates): 30 of the 90 public stars (11 of the 58 that had no earlier report: corrected on the page, 7a56c87), 19 of the 31 second-witness stars; control 4 of 44 random stars. None in Kostov's checked 10,001. **The 12 new stars: none in VSX, Chen 2020 or Gaia's eclipsing list; in Kostov's long list only 4314937317737007872** (and Snowstar38's 1643654267301464320). TIC numbers are in recheck.json. Earlier reports that count: Sigurdsson (542705509111001344), Snowstar38 one eclipse each (1704665205455062400, 4314937317737007872). So 9 of the 12 have no earlier report in the lists asked. Villanova and GitHub issues are not asked yet for them.
