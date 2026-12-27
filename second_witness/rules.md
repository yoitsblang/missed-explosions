# E3 A second witness for stars that were seen in eclipse only once: rules (27 December 2026, 05:00 ET, clock time, before any of these light curves was looked at for this purpose)

**Why.** Snowstar38, "Eclipses by Appointment" (GitHub, state 27 Dec 2026 06:38 UT), calculated eclipse dates from Gaia DR4 orbits, looked in TESS and accepted 5,228 stars. 256 more stars showed ONE convincing eclipse on a calculated date ("plausible: one eclipse, not counted") and 76 are "held". TESS looks at a place for a month now and then, so for slow orbits the second eclipse may take many years. ZTF has looked every few nights since 2018. If ZTF saw the same star dark on a date that fits the TESS eclipse and Gaia's period, the eclipse has repeated, and with a different telescope.
Overlap known before the start: 22 of the 256 are in my own list E1 and had their light curves downloaded; three of them (1746995441051126528, 1928017729779999488, 3026212451862811904) came out of E1 already. They are counted apart.

**Sample.** All stars of the two lists with outcome "plausible: one eclipse" (first group) and "held" (second group, reported apart), declination over -28, G 12.5 to 18, TESS depth at least 3 %. ZTF data release 24 through SNAD, at least 100 good nights.

**Test for one star.** Known: middle T1, length D and depth d of the TESS eclipse; Gaia's period P with its error. Trial periods: P +- 3 errors in steps that move the furthest ZTF night by D/8. For each trial period: chi-square of the ZTF exposures without eclipse minus chi-square with an eclipse (trapezoid with length D, depth free between 0.5 and 1.6 times d, the same in all filters within 30 %), each exposure limited to 20 units. S = the largest value over all trial periods.
**Control for each star.** The same with T1 moved to 40 other places in the orbit (at least 2 D away from T1). Same number of trial periods, so the freedom is the same.
**"Seen again"** needs all of: (1) S larger than in all 40 controls, (2) S at least 25, (3) at least one night, or two exposures, that is darker by at least half of the depth and by 5 times the scatter of the star, (4) no more than one good night inside the flat part of the eclipse that shows normal light.
"Two solutions": if another period, that is not the same within the error, reaches S - 9, it is named; the repeat counts, the period does not.
**False alarms of the whole list:** the same rule with one of the 40 controls in the place of the real T1 (compared with the other 39), all stars, 40 times: average number of "seen again".
**Also counted:** stars where ZTF had good nights inside the calculated eclipse for every allowed period and saw nothing: "not repeated".

**What will be said.** The find of the star belongs to Snowstar38; ours is only the second eclipse and the better period. Nothing is sent to them without Brandon's yes.
