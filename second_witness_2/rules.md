*Note for readers: E3 is the ZTF test of [part 1](../second_witness/rules.md). E5 is this test. The files with names like `e5pick.json` are my own working files; the stars and results are in the tables of this folder.*

# E5 A second witness from ASAS-SN: rules (27 December 2026, 20:17 ET, clock time, before any of these light curves was fetched)

**Why.** E3 asked ZTF whether stars with ONE eclipse in TESS (list of Snowstar38, "Eclipses by Appointment") were seen dark a second time. ZTF does not see the far south and is blinded by stars brighter than about 12.5. ASAS-SN sees the whole sky, and its new Sky Patrol V3 (open since December 2026) hands out 13 years of it.

**Sample.** The two groups of E3 (1 "plausible: one eclipse", 2 "held"), TESS depth at least 3 %, G 9.5 to 14.8, any declination, without the 31 that E3 already saw again: 208 stars, 136 of them never tested with ZTF (list `e5pick.json`, made from E3's files only).

**Data.** V3 curve, reduced flux, g and V. Rows are used if detected, error 0.15 mag or less, and none of the default warning bits 0x617. Each camera in each band is its own series with its own level (at least 20 rows), then the same slow-change filter as in E3. BJD minus 2400000.5. At least 100 good nights.

**Test, controls, "seen again", false alarms:** word for word as in E3 (fit of a trapezoid over Gaia's period +- 3 errors; S larger than all 40 shifted controls and at least 25; at least one dark night or two dark exposures; no more than one normal night in the flat part). Reported in two parts: never tested before, and tested in E3 but not seen there.

**Extra control.** The 31 stars seen again in E3 go through the same code. If ASAS-SN finds fewer than a third of those with depth over 10 % and G under 14, the method is called too weak for this list.

**Then.** Every "seen again" is looked at by eye (folded curve, raw images level if needed), compared with VSX and with TESS dates, and gets a calculated date for the next eclipse with an error. Dates are frozen in a file before they happen and never changed. The find of the star stays Snowstar38's.

---

## Result of the test, 20:51 ET, and part 2 (written 20:59 ET, before the TESS data of any star but one was fetched)

Result: never tested before 60 of 135 seen again (0.75 expected by luck), tested with ZTF but not seen there 10 of 72 (0.35 by luck), control stars 17 of 31. One of the 70 is known to be wrong or doubtful: TIC 381008526 (80.15 days here, 80.42 in Snowstar38's TESS list, one dark cycle).

**Part 2: ask TESS itself.** Sky Patrol V3 also hands out TESS light curves. For every one of the 70 stars the period and its error now come from ASAS-SN plus the ONE TESS eclipse; I have not looked at other TESS sectors. Seen already, by hand, and therefore not counted in the test: TIC 133486339 (two more eclipses on the dot).

For every calculated eclipse (cycle not 0) that falls into a TESS sector: middle = T + n P, allowed shift = 3 times the error of the period times n, at least 0.03 days and at most D/2. Baseline: median of the valid points from 0.75 D to 1.5 D away on both sides (at least 20 points in total). The window counts if the inner 40 % of the eclipse has at least 5 points and at least half of the expected number for that sector.
- **Hit:** the inner 40 % is darker than the baseline by at least half of the depth and by 5 times the scatter of the mean (best shift within the allowed range).
- **Miss:** darker by less than a quarter of the depth at every allowed shift.
- Between: unclear. **Control:** the same with the period moved by 12 fixed parts of the orbit (0.12 to 0.88).
Hits, misses, unclear are all reported.

**Change to part 2 (written 21:42 ET).** Sky Patrol V3 hands out TESS data too slowly (about two minutes per star, then "too many requests"). Six stars had been read that way: one hit (TIC 92026919), no miss. The test now runs for all 70 stars on NASA's own image cut-outs (TESScut, 11 x 11 pixels, own circular aperture, 1.6 pixels), and only for the months in which a calculated eclipse falls. Three details had to follow: (a) the baseline is a straight line through both sides, with at least 5 points on each side, not one median; (b) controls are places in the same months, at least 1.5 D away from the calculated middle, not moved periods; (c) the depth is measured in a small aperture and can come out smaller if a neighbour adds light. Limits for hit and miss are unchanged. This was written while the new run was at star 9 of 70.

## Change to the scoring schedule, 30 December 2026, 11:52 ET (written before any eclipse had been scored)

The first eclipse of the forecast fell on 28 December 2026 at 12:07 UT.
Its window closed on 28 December, so by the rule in `score_asassn.py`
("every eclipse whose window closed more than two days ago") it was
scored today, 30 December. The answer came back **none**: no measurement
at all.

The reason is not the star and not the forecast. **Sky Patrol's public
light curves run behind.** Measured just now on the first seven stars of
the forecast, the age of the last published point was:

| star (Gaia DR4) | declination | last point | days behind |
|---|---|---|---|
| 1253131857651613568 | +20.90 | MJD 61392.52 | 12.2 |
| 4248704901894307584 | +5.74 | 61386.04 | 18.7 |
| 3934125244965340928 | +15.66 | 61402.35 | 2.3 |
| 4105700426765386752 | -12.55 | 61344.01 | 60.7 |
| 5354298031573453312 | -53.61 | 61362.05 | 42.7 |
| 4122582293933893504 | -18.69 | 61322.76 | 81.9 |
| 1994266810051406976 | +54.04 | 61395.26 | 9.4 |

Median 18.7 days, worst 81.9. A clock rule of two days was never going to
work, and it would have turned almost every eclipse into a "none" that
somebody could later mistake for a failed prediction.

**The new rule, and exactly what it does and does not change.** An
eclipse is scored when **that star's own published light curve reaches at
least two days past the end of the eclipse window** - a condition on the
data, not on the calendar, checked per star. Until then the eclipse is
listed as waiting, with how many days short its curve is. The scoring is
re-run monthly. An eclipse whose curve has still not reached it 180 days
after the window closes is reported as **not covered**, and counted
nowhere.

**Nothing about what counts as a hit is touched.** The definitions of
dark, normal and unclear, the quarter-length window, the 400-day
baseline, the eight wrong times and the 80 / 50 per cent thresholds all
stand exactly as written on 27 December. This is a change to *when we
look*, made at a moment when **no eclipse had been scored at all**, so no
result could have influenced it. The only outcome seen before the change
was "no measurement", and that is the thing being fixed.
