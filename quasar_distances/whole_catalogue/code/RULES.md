# Rules and log: the whole catalogue against SDSS and DESI

Written on 1 January 2027, 17:25, before any comparison. Later changes are marked.

**References.** S1: SDSS DR16 quasar catalogue. S2: SDSS pipeline, no warning flag. S3: SDSS DR20. D1: DESI DR1 main catalogue, no warning flag. D2: DESI DR1 quasar catalogue. Nearest match within 1.5 arcseconds.

**Groups.** P: measured redshift. C: candidates with an estimated redshift. B: no redshift.

**Discrepancy.** |dz|/(1+z) above 0.01 against any reference.

**One source counts once.** The SDSS quasar catalogue and the SDSS pipeline read the same spectrum, so they are one witness. If the catalogue cites SDSS and equals SDSS, that is one witness too.

**Verdict.** "Catalogue wrong" needs two separate witnesses that agree within 0.01 with each other and not with the catalogue (Gaia: within 0.05, and more than 0.1 from the old value). Everything undecided is listed as open.

**Stop rule (17:40).** Fewer than 50 new settled corrections: short answer, no further work.

**Controls.** Positions shifted by 30 arcseconds. Planted wrong values in a blind look at the spectra. Right values against borrowed wrong ones for the Gaia test: 3,979 right, 33 wrong.

## Log
- 17:53 First counts. 895,761 entries compared. Galaxy labels above redshift 1.5 are no witness: DESI gives 1.637 again and again to spectra without features.
- 17:58 Gaia's rough values (Quaia) added as an outside check.
- 18:07 First blind look, 175 panels, 12 planted wrong values: all 12 caught. SDSS together with Gaia was wrong in 3 cases, because Quaia was trained on SDSS values. All 8 such rows dropped.
- 18:07 Differences under 0.03 are mostly absorption and line shifts. They are listed, but not called corrections. New rule: a correction must be larger than 0.03.
- 18:09 Second look, 295 panels, 12 more planted values: all 12 caught.
- 18:13 Correction: three "not a quasar" cases were wrong files (rounded ID numbers). All 345 SDSS-V files were then checked against the catalogue row. With the right files the three cases fit the new value.
