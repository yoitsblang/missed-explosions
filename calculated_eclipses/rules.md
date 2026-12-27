*These are the rules as they were written on 26 December 2026 before the first light curve was opened. Earlier work that was found later is named in the [README](README.md).*

# E1 Eclipses that nobody has seen yet: rules (26 December 2026, 22:42 ET (file time; a first version said 22:55 by a wrong guess), before any light curve was opened (first download 22:45))

**Idea.** Gaia DR4 (December 2026) measured the orbits of millions of double stars from their wobble on the sky. Some of these orbits are seen exactly from the side. Then one star passes in front of the other once per orbit, and the date can be calculated from the wobble alone. With orbits of months to years such an eclipse lasts about a day, so nearly all of them must have been missed. We calculate the dates, look in the old ZTF pictures on exactly those nights, and give the date of the next one.

**Why it matters.** Orbit from the sky + eclipse = both masses and both sizes of the stars without any model. For orbits of a year and more only a handful are known. A date in advance lets anybody with a small telescope catch the next one.

**Earlier work.** Rowan (arXiv 2612.19298, 11 December 2026) searched 1,085 bright edge-on Gaia orbits up to 243 days in TESS for the opposite sign (brightening by a white dwarf); 226 of 994 turned out to be eclipsing and were set aside, no list. Kawahara and others (2612.16695) likewise, 14,344 stars. A third paper (2612.32025) looks at outer orbits of known eclipsing pairs. Not found: a search for the ordinary eclipses, for orbits of a year and more, for fainter stars, or dates in advance. To be checked again by Gemini before anything is said in public.

**Sample.** Gaia DR4 `nss_two_body_orbit`, period over 40 days, error of the tilt under 2 degrees, tilt within 2.5 errors + 0.7 degrees of 90. No "Eclips..." solutions. ZTF part: declination over -28, G 13 to 18.

**Dates.** Conjunctions from period, periastron time, eccentricity and direction of periastron. Error of the date: P/(2 pi) x (error of a / a), plus number of orbits x error of P. Both conjunctions are used (Gaia cannot say which star is in front).

**Search in ZTF.** Nightly brightness per filter against the running median of the same star. *Low night*: fainter by more than 5 times the star's own night-to-night scatter and by more than 0.04 magnitudes, no bad-quality flag, and not contradicted by the other filter in the same night.
1. *Whole sample:* number of low nights inside the calculated windows (2 date errors + half a day on each side), compared with the same windows shifted by 40 other phases of the same stars. This is the proof that the method works at all; it has no free choice.
2. *Single star:* "seen" needs low nights in at least two different orbits that fit one eclipse phase (within the calculated length of an eclipse) inside the window, and at most one low night per 100 good nights elsewhere. One orbit only = "candidate".
3. Stars with many low nights everywhere (short-period eclipsing pairs, variables) are set aside and counted.

**Known examples.** Known long-period eclipsing doubles in the list must come out. Controls: shifted phases (above), and orbits with tilt between 70 and 80 degrees, which can not eclipse.

**Second telescope.** TESS where the date falls into an observed month, Gaia's own brightness measurements, ASAS-SN or ATLAS. "Confirmed" only with a second telescope or at least three orbits.

**Prediction.** For every "seen" star: date, error, depth, length of the next eclipses in 2027 and 2028, in a dated file that is never changed. Hit: at least half of the depth within 2 errors + half the length. Miss: good coverage of the whole window without it. Baseline: a random date in the same orbit.
