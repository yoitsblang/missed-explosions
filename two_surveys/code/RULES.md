# JOINZ — do DESI redshifts pile up where a spectral break lands on a camera join?

Rules written before the data were read. Frozen 30 December 2026, 08:52 ET.
Any change below this line is written in the Log at the bottom, with its time
and its reason.

## Where the question comes from

DESI takes every spectrum with three cameras at once: a blue one
(about 3600 to 5930 angstrom), a red one (about 5660 to 7720) and a
near-infrared one (about 7420 to 9824). The three are glued into one
spectrum. At the two glue lines the noise changes and a small step can
appear that belongs to the instrument, not to the sky.

The redshift of a galaxy or quasar is read by sliding template spectra
along in wavelength until the templates' features sit on the features in
the data. A **step** in the data is itself a feature. So a template whose
strongest edge (the 4000 angstrom break, the Lyman break, the blue edge of
a broad line) lands exactly on a glue line can be rewarded for the
instrument's step instead of for anything real.

If that happens even rarely, the published redshifts must show narrow
spikes at the handful of redshifts where a template edge falls on a glue
line — and nowhere else.

This came out of one object (WEE 34) where our own best evidence turned
out to sit on the blue-red glue line. If it could fool us, it can fool a
fitting program, and then it is not one object but a population.

## The prediction, written before looking

Glue lines: **5795 angstrom** (blue/red) and **7570 angstrom** (red/near-infrared),
each taken as the middle of the overlap.

For a rest-frame feature at wavelength L, the redshift that puts it on a
glue line is z = (glue / L) - 1. The features that drive template fits:

| Feature | Rest, angstrom | z at 5795 | z at 7570 |
|---|---|---|---|
| Lyman alpha | 1215.7 | 3.767 | 5.227 |
| C IV | 1549.5 | 2.740 | 3.885 |
| C III] | 1908.7 | 2.036 | 2.966 |
| Mg II | 2799.1 | 1.071 | 1.705 |
| [O II] | 3727.4 | 0.555 | 1.031 |
| Ca H and K / 4000 break | 3950 | 0.467 | 0.916 |
| H beta | 4861.3 | 0.192 | 0.557 |
| [O III] | 5006.8 | 0.157 | 0.512 |
| H alpha | 6562.8 | — | 0.153 |

These 17 redshifts are the only places a spike is predicted. **No other
value counts as a hit.**

## What counts as a hit

1. Build a histogram of published DESI DR1 redshifts in bins of 0.002,
   keeping only rows the survey itself calls good (`zwarn = 0`) and
   primary (`zcat_primary`).
2. For each bin, compare its count with a smooth local background: the
   median of the bins within +/-0.05 in redshift, leaving out the five
   bins nearest the one being tested.
3. A **hit** is a bin whose count is more than 5 sigma above that local
   background, with sigma taken as the square root of the background
   (Poisson), AND which sits within one bin of a predicted redshift.
4. The test is only passed if hits cluster on the predicted list far more
   often than chance allows (point 5).

## Controls, decided in advance

- **Chance.** Draw 10,000 sets of 17 redshifts at random from the same
  range as the predictions and count how many land within one bin of a
  5-sigma spike. The real set must beat the 99.9th percentile of that.
- **Known spikes that are not ours.** Real astronomy also makes narrow
  features in a redshift histogram: z near 0 (stars and the local
  universe), and redshifts where a strong SKY line sits on a galaxy line.
  Sky-line redshifts are computed from the bright night-sky lines
  (5577.3, 5889.9, 5895.9, 6300.3, 6363.8, 6863, 7341, 7913, 8344, 8827
  angstrom) crossed with the same feature list, and any hit that falls on
  BOTH a glue-line prediction and a sky-line prediction is thrown away,
  not counted for either.
- **A different survey.** SDSS splits its light at about 6000 angstrom
  with a different instrument. Its glue line predicts a different set of
  redshifts. If the effect is real and instrumental, SDSS must spike at
  ITS value and not at DESI's, and DESI must spike at DESI's and not at
  SDSS's. This crossed test is the strongest single piece of evidence
  available and is required before the claim may be called solid.
- **Object type.** A glue-line fit should hurt the faint and the
  featureless most. Objects in the hit bins must be fainter, or have
  lower `deltachi2` (the margin by which the best fit beat the next one),
  than objects in neighbouring bins. If they are not, the explanation is
  probably something else.

## What this cannot show

It cannot show that any individual redshift is wrong. It can show that a
set of redshifts contains more objects at certain values than physics
allows, and point at which ones to re-measure.

## Log

1. **30 Dec, 08:52 ET.** Rules frozen before any histogram was pulled.
   Astro Data Lab's query service was answering "too many clients
   already"; the query waits and retries.

2. **30 Dec, 09:10 ET.** SDSS done first, because its archive answered. No
   narrow spike anywhere: 0 of its predicted redshifts show one, in
   quasars or in galaxies, and the same holds when the two SDSS
   spectrographs (dichroic 6000 and 6150 angstrom) are tested separately
   against their own value. The finder was checked by planting extra
   objects into single bins: in quasars an added pile of 56 to 255 objects
   (0.007 to 0.034 percent of the survey) is caught, in galaxies 82 to
   7,105 (0.005 to 0.27 percent), the range being wider there because real
   clusters of galaxies make the background lumpy.

3. **30 Dec, 09:20 ET. The first design was wrong and is replaced.** The
   glue is not a line, it is an overlap 270 angstrom wide. A feature
   anywhere inside it could be affected, which in redshift is a band about
   0.07 to 0.10 wide, not a bin of 0.002. So a real effect would look like
   a broad bump, and a broad bump cannot be told apart from clusters of
   galaxies and from the way targets were picked. The narrow-spike test
   above therefore only rules out the sharpest possible version of the
   effect. It is kept and reported as that, no more.

   **The replacement, decided now, before the data were pulled.** Use the
   objects that both DESI and SDSS have measured. Two instruments, two
   different glue lines, the same sky. For each object take
   d = (z_DESI - z_SDSS) / (1 + z_SDSS) and call the pair a disagreement
   when |d| > 0.01, which is far larger than either survey's stated error.
   Then ask one question of each disagreeing pair: at its own redshift,
   does one of the nine template features fall inside that instrument's
   overlap, 5660 to 5930 or 7420 to 7720 angstrom for DESI, 5800 to 6350
   for SDSS?

   - **Hit:** disagreements are enriched in an instrument's own overlap
     band compared with the agreeing pairs of the same survey, and the
     enrichment is on the side whose value is the odd one out.
   - **Chance:** the agreeing pairs give the base rate directly; a
     binomial test on the same numbers gives the probability. In addition
     the overlap bands are slid to 50 wavelengths that are not glue lines,
     and the real bands must beat all of them.
   - **Thrown away:** pairs where BOTH instruments have a feature in their
     own overlap at that redshift, and pairs within one bin of a bright
     night-sky line, counted for neither side.
   - **What would kill it:** if the enrichment is the same for DESI and
     SDSS bands regardless of which value is the odd one out, the cause is
     astrophysics or target selection, not the instrument.

4. **30 Dec, 09:33 ET. A shortcut that did not work, written down so
   nobody tries it again.** While the archive was refusing, I tried the
   same question inside SDSS alone, using the two redshifts it publishes
   for every spectrum: the best fit over all templates, and the best fit
   with quasar templates left out. They come from the same light, so the
   sky and the targeting cancel. It is degenerate. For 1,776,821 BOSS
   galaxies the two numbers are identical in every single case, so there
   is no ambiguous population to test. For the older SDSS spectrograph the
   second number is a placeholder, so they differ in 100 percent of cases.
   For BOSS quasars they differ in 32 to 45 percent, but that is the
   trivial effect of taking quasar templates away from a quasar, and the
   control confirms it: sliding the band to 35 wavelengths that are not a
   dichroic gives a stronger apparent signal (up to 175 sigma) than the
   dichroic band itself (which is negative, -56 sigma). No information
   about camera joins is in this comparison.

5. **30 Dec, 09:50 ET. The pair test, settled in full before the match was
   run.** Astro Data Lab is still refusing connections, so the pairs are
   built here instead of by the archive: every DESI DR1 quasar with
   `redshift_warning = 0` (through SPARCL) against every SDSS DR18 quasar
   with `zWarning = 0` and `sciencePrimary = 1` (through SkyServer).
   - **Match:** nearest neighbour within 1 arcsecond, and only where that
     neighbour is unique within 3 arcseconds on both sides.
   - **Disagreement:** |z_DESI - z_SDSS| / (1 + z_SDSS) > 0.01.
   - **DESI bands:** a template feature inside 5660-5930 or 7420-7720
     angstrom at z_DESI. **SDSS band:** inside 5650-6350 at z_SDSS.
   - **The crossed test, which is the whole point.** If camera joins cause
     redshift errors, the disagreement rate rises when the DESI value puts
     a feature in a DESI band, AND rises when the SDSS value puts one in
     the SDSS band, and each rise is carried by pairs where that
     instrument is the odd one out. If instead both bands show the same
     rise in the same pairs, the cause is astrophysics or target
     selection and the claim fails.
   - **Chance:** both bands slid to 50 wavelengths that are not a join;
     the real bands must beat every one of them.
   - **Thrown away:** pairs where both instruments have a feature in their
     own band at their own redshift.
   - Quasars only. They are where the effect should bite, their templates
     have the broad features that a step can imitate, and the galaxy
     histogram is too lumpy for a band this wide.

6. **30 Dec, 09:54 ET. Result. The camera-seam idea is wrong, and the
   data say what is right instead.**
   - 1,702,694 DESI DR1 quasars against 751,762 SDSS DR18 quasars gave
     **353,062 matched pairs**. **2,675 of them (0.76 percent) disagree**
     by more than 1 percent; 1,239 by more than 10 percent.
   - **First pass looked like a hit and was not.** Disagreements were
     1.5 times more common when a feature sat in a seam band, 6.8 sigma
     for DESI and 10.6 sigma for SDSS. But that first control did not go
     through the same steps as the test. When the control was rebuilt to
     mirror the procedure exactly - 200 made-up seam positions, each run
     through the identical code - the real seams were beaten by 40 of 200
     controls for DESI (p = 0.20) and 18 of 200 for SDSS (p = 0.095). The
     binomial sigma was far too generous because the disagreement rate
     changes strongly with redshift on its own.
   - **The deciding picture.** Plot the disagreement rate against where
     the carbon line actually falls, in steps of 100 angstrom. A seam
     would make a step inside the band and a drop outside it. Instead the
     rate climbs smoothly from 0.3 percent at 4,500 angstrom to about 4
     percent at 7,000, straight through both seams, and keeps climbing
     past the far edge of the SDSS seam. **So camera joins do not bias
     these catalogues at the level this test can see.** The claim is
     dropped.
   - **What the disagreements really are.** A swapped line leaves a
     fingerprint: the ratio (1 + z_one) / (1 + z_other) equals the ratio
     of the two lines that were confused, the same number every time.
     600 of the 2,675 disagreements (22 percent) land on one of those
     ratios, and **of the 1,239 serious ones, 568 (45.8 percent)** do;
     of the 750 that differ by more than 30 percent, 51.6 percent.
     Biggest: C IV read as Lyman alpha (135), Mg II as Lyman alpha (115),
     H alpha as [O III] (63), [O II] as He II (59).
   - **Control for that.** 500 made-up sets of 54 ratios that are not a
     line pair catch 25 pairs between them on average and at most 145.
     The real list of line ratios catches 600.
   - **Prior work.** Line confusion is a known failure of redshift
     fitting and both surveys say so; Redrock's own paper (2026) and
     DESI's sample papers discuss it, and Low-redshift Interlopers in the
     SDSS DR16 z > 5 Quasar Catalog (2026) is a worked example. Searched
     arXiv, Zenodo, Europe PMC, Crossref, OpenAlex and Skydex for a
     camera-join test and for a measured breakdown of DESI-SDSS quasar
     disagreements by which lines were swapped; found none.
   - **What this does not show.** It does not say which of the two values
     is right in any single case. It does not cover objects only one
     survey observed. A pair that agrees can still be wrong in the same
     way twice.

7. **30 December 2026, 10:05 ET. The flag test, written down before the
   numbers exist.** Both surveys ship a quality flag with every redshift,
   and everybody who builds a sample cuts on it. The question is whether
   that flag catches these disagreements.

   Already fixed by the earlier run: every DESI object in the sample has
   redshift_warning = 0, because that was the condition of the pull. So
   the whole DESI side is, by construction, flagged clean. The open side
   is SDSS, and the SDSS sample was pulled WITHOUT a flag cut.

   - **What is measured.** The fraction with SDSS zWarning = 0 in: all
     matched pairs; the pairs that disagree by more than 1 percent in
     (1+z); more than 10 percent; more than 30 percent; and the subset
     with a named line swap.
   - **The null, stated now.** The flag knows nothing about these cases,
     so the clean fraction among serious disagreements is the same as
     among all matched pairs. The alternative, if the flags work, is that
     the disagreements are strongly enriched in zWarning != 0.
   - **How it is decided.** A two-sided binomial comparison of the clean
     fraction in the serious set against the clean fraction in the whole
     matched set, with the number of pairs that survive every cut
     reported first, before any rate.
   - **What would make the answer uninteresting.** If almost all serious
     disagreements turn out to be flagged, the finding is simply that the
     flag works and the user should cut on it. That would be reported as
     the result, not buried.
   - **One thing I cannot do.** DESI's own confidence number
     (deltachi2) is not served by SPARCL, so the DESI side cannot be
     graded beyond its zero warning. Said here so it is not presented
     later as a choice.
   - **Matching is not redone.** The same positional match, the same
     radius and loneliness, the same thresholds. Only a column is added.

8. **30 December 2026, 10:08 ET. Correction to entry 7, before any
   number was read.** The re-pull shows the earlier SDSS sample was
   already the clean-flag subset: 1,105,286 SDSS quasar spectra exist,
   753,228 of them have zWarning = 0, and the earlier sample held
   751,762. So the question in entry 7 answers itself by construction -
   every pair already passes both flags - and asking it that way would
   have been a trick.

   The question that is actually open, written down now:

   - **Does the flag catch these errors at all?** Match the clean DESI
     quasars against ALL 1,105,286 SDSS quasar spectra, flagged and not,
     with the identical matcher. Then compare the disagreement rate among
     pairs whose SDSS side is clean with the rate among pairs whose SDSS
     side is flagged.
   - **The null.** The two rates are the same: the flag carries no
     information about this failure.
   - **If the flag works** the flagged pairs disagree far more often, and
     the useful number is then the catch rate: of every serious
     disagreement in the combined set, what fraction slips through with
     both flags clean. That fraction is what a person who cuts on the
     flags still inherits.
   - **Also measured, same run.** The line-swap fingerprint separately
     inside the clean and the flagged halves, because a swap is the one
     failure a goodness-of-fit flag is blind to by design: the wrong line
     fits the data beautifully.
   - **Honest about the sample.** Every rate in this entry is computed on
     the new pull, not spliced onto the old numbers. The earlier page's
     counts stay as they are and are not restated.
   - **Pre-registered guard.** The new matched count must land within a
     few percent of the old 353,062 on the clean half, or the pull
     changed something and the whole entry is void.

9. **30 December 2026, 10:30 ET. Which survey is right? The picture
   test, written down before the photometry is pulled.**

   So far the work says the two surveys disagree and names the mistake.
   It does not say who is wrong. The pictures can, for a part of the
   list, and here is the rule for how, fixed in advance.

   **The physics.** A quasar at redshift above 1.5 is so far away that
   its host galaxy cannot be separated from the bright middle in
   ground-based imaging: it is a point source. A galaxy at redshift below
   0.5 that is bright enough to have an SDSS spectrum is resolved. So the
   shape of the object in the imaging votes for one of the two
   redshifts.

   **The measurement.** For every disagreeing pair, take from SDSS
   PhotoObj: `type` (3 = extended, 6 = point), `psfMag_r`, `modelMag_r`,
   and the u-g and g-i colours. Resolved means `type = 3` AND
   `psfMag_r - modelMag_r > 0.3`. Point means `type = 6` OR
   `psfMag_r - modelMag_r < 0.1`. Anything between is undecided and is
   reported as undecided, not forced.

   **The verdict rule, fixed now.** Consider only pairs where one survey
   says z > 1.5 and the other says z < 0.5, which is where the shape test
   has any power.
   - resolved and `modelMag_r < 19.5` -> the nearer redshift is favoured
   - point and `modelMag_r > 18.0` -> the farther redshift is favoured
   - otherwise undecided

   **The control, which is the whole point.** The same rule is run on
   pairs where the two surveys AGREE, split into two groups:
   - agreeing at z > 1.5: how often does the rule call them resolved?
     That is the false-positive rate for "the nearer answer is right".
   - agreeing at z < 0.5: how often does the rule call them point? That
     is the false-positive rate the other way.
   Both error rates are reported with the verdicts, in the same table. A
   verdict is only worth stating if its error rate is small, and if it is
   not small, the whole test is reported as having failed.

   **What is not allowed.** No redshift, no survey name and no line-swap
   label may enter the shape rule. The photometry is pulled for the
   disagreeing and the agreeing sets with the same query, and the rule is
   applied blind to which set a row came from.

   **What this cannot do.** It cannot settle a pair where both answers
   are above 1.5 or both below 0.5. It cannot settle a faint resolved
   object, because a faint blend looks resolved. It gives a vote from the
   picture, not a measurement from a spectrum.

10. **30 December 2026, 11:06 ET. The same test on galaxies, written
    down before a single galaxy is pulled.**

    Everything so far is quasars, about a million objects. The galaxy
    catalogues are ten times bigger and feed far more work: clustering,
    the sound-horizon ruler, every photometric-redshift training set. The
    same two surveys have measured millions of the same galaxies twice.

    **What is kept identical to the quasar run.** The matcher, the 1
    arcsec radius, the 3 arcsec loneliness, the thresholds of 1, 10 and
    30 per cent in (1+z), the set-level control with 500 made-up ratio
    lists of the same size and the same range, with any fake landing
    within 1.2 per cent of a real ratio discarded.

    **The line list for galaxies, fixed now.** [O II] 3727.4, Ca II K
    3933.7, Ca II H 3968.5, the 4000 angstrom break at 3950.0, H-delta
    4101.7, H-gamma 4340.5, H-beta 4861.3, [O III] 4958.9, [O III]
    5006.8, Mg b 5175.0, Na D 5892.9, H-alpha 6562.8, [N II] 6583.5,
    [S II] 6716.4. Ratios from 1.0 to 6.0, as before. This list is
    different from the quasar one and is written here before use so it
    cannot be grown to fit.

    **The verdict rule for galaxies: colour, not shape.** Galaxies are
    resolved at every redshift, so the shape rule of entry 9 is useless
    here. Colour is not. A galaxy's g-r and r-i move with redshift in a
    way the data itself shows.
    - Build the empirical locus from the pairs where the two surveys
      AGREE: in bins of 0.01 in redshift, the median and the spread
      (median absolute deviation) of g-r and of r-i.
    - For each disagreeing pair, score both candidate redshifts by how
      many spreads the galaxy's colours sit from the locus at that
      redshift, adding the two colours.
    - A verdict is given only when one candidate scores at least 3 units
      better than the other, and only when the better one is itself
      within 3 units of the locus. Otherwise undecided.
    - **The error rate is measured, not assumed.** Take the agreeing
      pairs, give each one a false second redshift drawn from the
      redshift distribution of the real disagreements, and run the same
      scoring. How often the rule prefers the false value over the true
      one is the error rate, and it is reported with the verdicts. If it
      is above 5 per cent the rule is reported as failed, as the shape
      rule's second half was.
    - The locus is built only from agreeing pairs, and the agreeing pair
      being scored in the error test is left out of its own bin.

    **What is not allowed.** No survey name enters the colour rule. The
    line-swap label is computed separately and is not used to decide
    anything.

    **What may make this come out empty.** Galaxy redshifts are easier
    than quasar redshifts: the lines are narrow and there are many of
    them. The disagreement rate may be so low that nothing is left after
    the cuts. That result would be reported as it stands.

### Note added while pulling the galaxies, 30 Dec 2026, 11:19 ET

Not a change to the rule, a fault found in the pulling and written down
here because it would otherwise be invisible.

SkyServer's search service returns at most 500,000 rows. The slice
0.45 < z <= 0.55 came back with exactly 500,000 galaxies, which is the
cap and not a count: the answer was cut off at an arbitrary place. That
file was deleted unread and the range was pulled again in three narrower
slices, which together returned 503,147 galaxies. The top slice,
z > 0.65, came back with 499,574, just under the cap, so it was pulled
again in three slices as well; those returned 116,051 + 173,658 +
209,865 = 499,574, exactly the original number, which shows that slice
had not been cut. Every slice used below is under the cap and its count
is a real count.

No number in the test was looked at before this was fixed.

### Second note, 30 Dec 2026, 11:43 ET, still before any galaxy result

A dry run of the galaxy code on a made-up stand-in file (built from SDSS
rows with swaps planted by hand, so no real galaxy answer was seen)
turned up something that matters more than a bug, and it is written here
before the real run.

**The fingerprint may not transfer from quasars to galaxies at all, and
the reason is geometry, not data quality.** A quasar's strong lines run
from Lyman-alpha at 1,216 angstrom to H-alpha at 6,563: a factor of
five. A galaxy's run from [O II] at 3,727 to [S II] at 6,716: a factor
of 1.8. The ratios a swap can produce are therefore squeezed into a far
shorter stretch, and they crowd.

Measured, with the same 0.4 per cent tolerance the test uses:

| | ratios | span | separable groups | share of the span within tolerance of some ratio |
|---|---|---|---|---|
| quasar list, 11 lines | 54 | 1.030 to 5.399 | 44 | **23.6 per cent** |
| galaxy list, 14 lines | 91 | 1.003 to 1.802 | 25 | **66.5 per cent** |

For quasars, a ratio that lands on a named swap has landed on something
that occupies under a quarter of the available room, and 91 of the 91
ratios can be told apart into 44 distinct positions. For galaxies, two
thirds of the room is already covered, and the 91 ratios collapse into
25 positions that the tolerance cannot separate. A galaxy disagreement
has a two-in-three chance of "sitting on a named swap" for no reason at
all.

**What follows from that, decided now:**
- The headline fraction for galaxies is reported **next to the 66.5 per
  cent**, never alone. A bare "x per cent sit on a line swap" would be
  close to meaningless.
- Only the set-level control decides anything. If the real list does not
  beat 500 made-up lists of the same size drawn over the same span, the
  galaxy fingerprint is reported as **not working**, and that is the
  result.
- The per-swap table is printed one row per group of ratios that cannot
  be told apart, with the number of alternatives named, instead of
  repeating the same pairs under four headings.
- The control draws over the span the galaxy ratios actually occupy,
  1.003 to 1.802, not over the 1.02 to 6.0 of the quasar run. Drawing
  over the wider range would scatter the fakes where no real ratio can
  sit and make the control far too easy. This is what "the same range"
  in entry 10 was meant to say.
- If the exclusion rule leaves too little room to place 500 sets of
  fakes, that is itself reported, with the share of the span that is
  free.

The colour verdict rule of entry 10 is untouched by any of this: it does
not use the fingerprint.

11. **30 December 2026, 11:53 ET. One survey against itself.**

    Every comparison so far needed two surveys and a position match, and
    a reader can always answer: maybe the two catalogues are not pointing
    at the same object, or maybe one survey is simply worse. There is a
    way to remove both objections at once.

    DESI observed many targets more than once. The file already on disk,
    `desi_qso.csv`, is every DESI DR1 quasar spectrum with
    `redshift_warning = 0`, and **60,316 of its rows share a position
    with another row to the last decimal place** - the same object,
    measured again, by the same telescope, reduced by the same pipeline,
    and passed clean by the same flag both times.

    **What I have already seen, before writing this, and must say so.**
    Of those 60,316 repeated-position pairs, 198 (0.328 per cent) differ
    by more than 1 per cent in (1 + z), 99 differ by more than 10 per
    cent, and the median difference is 0.000124. Those three numbers were
    computed before this entry existed. They are reported as what they
    are: a count I looked at first. **The test below has not been run.**

    **The test, fixed now.** Take the pairs that differ by more than 1
    per cent. Form the ratio (1 + z_a) / (1 + z_b), larger over smaller.
    Ask how many sit within 0.4 per cent of a ratio from the SAME eleven
    line list used for the quasar page - Lyman-beta + O VI 1033.8, Lyman
    alpha 1215.67, Si IV 1399.8, C IV 1549.5, He II 1640.4, C III] 1908.7,
    Mg II 2799.1, [O II] 3727.4, H-beta 4861.3, [O III] 5006.8, H-alpha
    6562.8 - ratios above 1.0 and at most 6.0. Nothing added, nothing
    dropped.

    **Control, identical to the published one.** 500 made-up sets of the
    same number of ratios, drawn between 1.02 and 6.0, with any fake
    landing within 1.2 per cent of a real ratio thrown away. The real
    list must beat the made-up ones.

    **What would make this fail, written now:**
    - If the real line list does not clearly beat the 500 made-up sets,
      the repeats carry no line-swap signal and that is the answer.
    - If almost every repeated position has a difference of exactly zero,
      the repeats are the same spectrum served twice rather than two
      measurements, and the whole thing is void. The count of
      exactly-zero differences is reported.
    - If the repeated positions turn out to be concentrated in one part
      of the sky or one program, that is reported too, because then they
      are not a fair sample of the survey.

    **Why this matters more than the crossed test.** There is no position
    match to doubt, no second pipeline to blame and no question of which
    survey is better. If a survey gives one object two answers that
    differ by a factor, and marks both answers clean, the flag cannot be
    doing the job people use it for. The crossed test argued that from
    outside. This argues it from inside.

    **What it still cannot do.** It cannot say which of the two answers
    is right. It cannot be turned into a rate for the survey as a whole,
    because objects chosen for a second look are not a random sample.
    Both limits are stated with the result.

### Added to entry 11 at 11:53 ET, after seeing what the repeats are and before the cross-check is run

Checked three of the disagreeing positions against SPARCL's own fields.
The two rows are not a coadd and its parts. They are two separate
observations of the same target: one from the **dark** program with a
long exposure (850 to 1,250 seconds), one from the **bright** program
with a short one (500 to 630 seconds). The long one is the row DESI marks
`specprimary`, which is the value its published catalogue carries; the
short one is not published as the answer.

That changes what the result means, and the change is written here before
anything else is computed. **It is not a claim that DESI's published
redshift is wrong 99 times.** It is a measurement of how often the same
pipeline, handed the same object twice, returns two answers that differ
by a factor - while passing both.

**The cross-check, fixed now.** For every one of the 198 disagreeing
repeats, look for an SDSS quasar spectrum within 1 arcsecond, alone
inside 3 arcseconds, with `zWarning = 0`, in the same file already used
for the published test. Then:
- compute which of DESI's two values is closer to SDSS's, in (1 + z);
- report three counts: the primary (long exposure) is closer, the
  non-primary (short exposure) is closer, no SDSS spectrum;
- no threshold, no tuning, no object dropped for any other reason.

**What each outcome would mean, decided now.** If the primary is closer
far more often than the non-primary, the published catalogue is mostly
taking the right one of the two and the short exposures are the weak
link. If the two are close to even, then the pipeline's choice is no
better than a coin toss on these objects and some published values are
wrong. If the non-primary is closer more often, that is a result about
the choice rule itself. All three are reported as they come.

### Third note on entry 11, 12:05 ET, before any SDSS repeat is pulled

As entry 11 stands it tests one survey and names it. That is not fair
unless the same test is run on the other one, so it is being run, and the
rule is written here first.

SDSS also observed many quasars more than once. `SpecObj` serves only the
chosen spectrum per object; the repeats live in `SpecObjAll`, where
`sciencePrimary = 0` marks the ones the catalogue does not publish.

**The SDSS test, identical in every part that can be identical.** Pull
every SDSS quasar spectrum with `zWarning = 0` that shares its
`bestObjID` with another such spectrum. Pair them the same way, apply the
same thresholds of 1, 10 and 30 per cent in (1 + z), the same eleven-line
list, the same 0.4 per cent tolerance, the same 500 made-up sets drawn
between 1.02 and 6.0 with the 1.2 per cent exclusion.

**One difference, stated now because it cannot be removed.** DESI's
repeats were found by identical coordinates; SDSS's are found by a shared
object identifier, which is the survey's own statement that two spectra
are the same object. The identifier is the better definition. If the two
rates differ, that difference in method is named as a possible cause
before any other explanation.

**How the answer will be reported, decided now.** Both rates go in the
same table, with the number of repeat pairs each rests on. If SDSS's rate
is similar, the page says the problem belongs to the method of reading
redshifts and not to either survey, and the section is renamed. If SDSS's
is much lower, that is said plainly too, and so is the opposite. No
outcome gets a softer word than another.

---
*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

### Fourth note on entry 11, 30 December 2026, 12:21 ET: a fault in my first SDSS run, and the answer

The first time I ran the SDSS half of this test it said 7.405 per cent of
SDSS's repeat pairs disagree by more than 1 per cent, against DESI's 0.328
per cent. That number was wrong and nothing was published or posted from it.

The fault. SDSS names each object with a 19 digit number (`bestObjID`, for
example 1237663479262609487). My script read the file with `numpy.loadtxt`,
which turns every column into a 64 bit floating point number. That kind of
number holds about 16 digits exactly; past that it rounds. So neighbouring
objects, whose identifiers differ only in the last few digits, were rounded
to the same value and glued together into "repeat pairs" that are not
repeats at all: two different quasars, at two different redshifts, counted
as one object disagreeing with itself. That inflates the disagreement rate
and nothing else.

How it was caught. A separate, quickly written check that split the same
file by spectrograph read the identifier as an integer and reported 519 and
529 disagreements over 212,243 pairs. 519 + 529 = 1,048, which is 0.494 per
cent, not 7.405 per cent, and the two runs read the same files. Two numbers
that cannot both be right is the signal; the identifier was the only thing
the two runs treated differently.

The fix. Read the file with Python's `csv` module and keep `bestObjID` a
64 bit integer. The rule for anyone repeating this: never let a catalogue
identifier of more than 15 digits pass through a floating point number.

The answer, by the rule written down before any SDSS number existed.

| | DESI DR1 | SDSS DR18 |
|---|---|---|
| repeat spectra | 60,316 pairs on 56,833 positions | 212,243 pairs on 121,086 objects |
| exactly the same redshift | 130 (0.22%) | 105 (0.05%) |
| differ by more than 1% | 198 (0.328%) | 1,048 (0.494%) |
| differ by more than 10% | 99 (0.164%) | 542 (0.255%) |
| differ by more than 30% | 64 (0.106%) | 335 (0.158%) |
| median difference | 0.000124 | 0.000237 |
| of the >1% ones, on a named line swap | 66 (33.3%) | 224 (21.4%) |
| of the >10% ones, on a named line swap | 60 (60.6%) | 206 (38.0%) |
| made-up control beaten | 0 of 500 | 0 of 500 |

The two rates are the same size. SDSS's is about one and a half times
DESI's at every threshold, which is nothing like the 22 times the faulty
run claimed. The rule said: "If SDSS's rate is similar, the page says the
problem belongs to the method of reading redshifts and not to either
survey, and the section is renamed." That is what happens. The section
stops being about DESI.

One extra thing the SDSS data can say and DESI's cannot. SDSS took its
spectra with two different spectrographs (the original SDSS one and the
later BOSS one), and the file names which. Splitting the pairs:

| | pairs | differ >1% | >10% |
|---|---|---|---|
| both spectra from the same spectrograph | 178,465 | 519 (0.291%) | 362 (0.203%) |
| one from each spectrograph | 33,778 | 529 (1.566%) | 180 (0.533%) |

A pair observed twice on the same instrument disagrees 0.291 per cent of
the time; a pair observed once on each disagrees 1.566 per cent of the
time, five times as often, with a median 684 days between the two
observations. Both halves come from one survey and one pipeline, so this
is not a difference between teams. It says that a good part of what looks
like a survey disagreeing with itself is really two instruments being
compared, which is what a two-survey comparison does on every object. That
belongs on the page next to the ten objects.

## Entry 12, 30 December 2026, 12:39 ET: turn the picture rule on the self-disagreements

Written before any imaging for these objects has been asked for.

What this asks. The self-test (entry 11) found 1,048 SDSS and 198 DESI
objects where one survey gives two different redshifts for the same
object. It did not say which of the two is right. The picture rule from
entry 9 can say, for some of them, and it was validated on a different
sample before today.

The rule, unchanged from entry 9, copied here so it cannot drift:

    decided = (type == 3) AND (psfMag_r - modelMag_r > 0.3)
              AND (modelMag_r < 19.5)

An object that passes is resolved and bright: a galaxy whose shape is
visible, not a point. A quasar at the far redshift of the pair would be a
point source at that distance, so **the far value of the pair is the
wrong one**. Only this half of entry 9's rule is used; the point-source
half failed its control (52 per cent) and was thrown out on 30 December
and stays thrown out. Measured error rate of the half being used: 19 of
25,747, 0.074 per cent.

How it is run.

1. The positions are the ones already written out: `sdss_self_disagree.csv`
   (1,048 rows) and `self_disagree.csv` (198 rows). No new selection.
2. Imaging comes from SkyServer `PhotoObj` by position, 1 arcsecond, and
   the object must be alone inside 3 arcseconds, the same radii as entry 9.
3. One row per object. An object that fails any of the three conditions
   gets no verdict; it is not evidence either way.
4. For every decided object the near value is recorded as the right one
   and the far value as the wrong one, and separately whether the survey
   **publishes** the wrong one (SDSS `sciencePrimary = 1`, DESI
   `specprimary`). That second number is the one that matters to anyone
   using the catalogue.

What would make this fail, decided now.

- If fewer than 5 objects are decided in both surveys together, the
  answer is "too few to say" and it is reported as that, with the count.
- If the decided objects are not spread over the fingerprint (for example
  all of them one line pair), that is said plainly and the result is
  called narrow.
- The error rate quoted is from entry 9's sample, which is pairs across
  two surveys. These are pairs inside one survey. The physics the rule
  uses - whether the object is resolved - does not care which, but the
  rate is carried over and not re-measured, and the page must say so.
- If a decided object turns out to have a published redshift that matches
  neither of the two values, it is dropped and counted as dropped.

What each outcome means, decided now.

- Some objects decided, and the survey publishes the wrong one in a
  fair share of them: these are outright errors in a public catalogue,
  found without any outside data, and they go on the page as a list with
  coordinates so the survey can check them.
- Some objects decided, but the survey publishes the right one in nearly
  all: then the survey's choice of which repeat to publish is working,
  which is a good result about the survey and is reported as such, and it
  would soften entry 11's p = 0.30 finding on DESI.
- Nothing decided: reported as nothing decided. Not retried with looser
  thresholds.

**Correction to entry 12, written at 12:40 ET, still before any imaging
was read.** The rule above is incomplete as written. Entry 9's rule, and
the 0.074 per cent error rate measured for it, both apply only inside a
window: one of the two redshifts above 1.5 and the other below 0.5. That
is the regime where a wrong line name moves an object between "far
quasar" and "nearby galaxy" and where the control was measured. Carrying
the rule outside that window would be using an error rate that was never
measured there. So the window is part of the rule here too:

    in_window = (max(z_a, z_b) > 1.5) AND (min(z_a, z_b) < 0.5)

Only pairs in the window get a verdict. Pairs outside it are counted and
reported as out of scope, not as undecided. This narrows how many of the
1,048 and 198 can be decided, and that is the honest cost of using a rule
only where it was tested.

### Note on entry 12, 30 December 2026, 12:44 ET: a deviation, and the count it changed

This has to be written down because it looks bad from outside and the
record should show it from inside.

Entry 12 says the imaging comes from SkyServer `PhotoObj` by position.
The first script I ran did not do that. It matched the positions against
`sdss_photo_*.csv`, the file of SDSS quasar spectra with imaging that
entry 9 had used. That file only holds objects that have an SDSS quasar
spectrum, so most DESI positions are simply missing from it: of the 22
DESI window objects only 2 were found at all. The run returned **2
decided objects**, both SDSS, which is below the threshold of 5 that
entry 12 had fixed, so it would have been reported as "too few to say".

I noticed the deviation, said so, and ran it again against `PhotoObj`
itself, which is what entry 12 asked for. That run finds **5 decided
objects**: the same 2 SDSS ones and 3 DESI ones that the first file
could never have contained.

Five is exactly the threshold. So the honest reading is: the second run
is the one entry 12 specified and the first was a mistake, but the
result only just clears the bar that was set before either run, and it
is reported as weak for that reason. Nobody should read five objects as
a rate. The counts along the way, from the corrected run: 58 of the
1,246 self-disagreements lie inside the validated window (36 SDSS, 22
DESI); 3 have no primary photometric object within 1 arcsecond; 0 are
crowded; 40 are not resolved by the rule; 10 are resolved but fainter
than 19.5.

All five are the same physical mistake: hydrogen-alpha, the strongest
line in a nearby galaxy's spectrum, taken for an ultraviolet line - twice
for Lyman-alpha and three times for magnesium two. Entry 12 said that if
the decided objects do not spread over the fingerprint, the result is
called narrow. It is narrow, and this is that call.

## Entry 13, 30 December 2026, 12:52 ET: what the repeat rows actually are, and a correction

This is a count, not a test. It was made because a single object found
while running entry 12 did not look like what entry 11 says the repeats
are, and a claim already on the public page rested on that.

What entry 11 and the page said. "DESI publishes one of the two: the row
it marks `specprimary`, usually the longer exposure. So the 99 are not 99
wrong published redshifts." That was checked on the 33 objects that also
had a clean SDSS spectrum, and on those 33 it was true.

What was found. All 198 self-disagreeing positions were asked of SPARCL
again, this time for `specprimary`, `survey`, `program`, `exptime` and
`specid`. 191 came back (7 returned nothing at the coordinates). Then:

- No object has all of its rows at one exposure time, so these really
  are different observations and entry 11 is right about that.
- Most objects have more than two rows: 21 have two, 107 have three, 28
  have four, and the rest up to fourteen.
- **97 of the 191 have two or more rows that SPARCL marks
  `specprimary = True` and whose redshifts differ by more than 1 per
  cent.** So "DESI publishes one of the two" is wrong as a general
  statement about what the service serves, and the page has to be fixed.
- Of those 97, in 56 the two primary rows sit in different survey phases
  or programs, which is expected if the flag means "best within this
  phase". **In 41 they sit in the same survey phase and the same
  program.** 48 of the 51 such pairs share one `specid` and one exposure
  time to the last decimal. Median disagreement 0.66 in (1+z), largest
  3.33; 41 of 51 over 10 per cent, 35 over 30 per cent. Both rows carry
  `redshift_warning = 0`.

What this does and does not say. It says that a person pulling DESI DR1
through SPARCL and keeping `specprimary = True`, which is the obvious way
to keep one spectrum per object, gets two contradictory redshifts for the
same target in these 41 cases. It does **not** say that DESI's own
`ZCAT_PRIMARY` column in the zall files behaves the same way; those files
were not read here, and the flag may be defined per phase there. That is
a question for the DESI team and for the people who run SPARCL, and it
will be put to them as a question, not as an accusation.

What changes on the page. The sentence quoted above is replaced by the
measurement, with both numbers, and the sub-section that rests on it is
rewritten to say the 20-to-13 comparison was made on the 33 objects where
a single primary row exists, which is a subset chosen by that condition.
The list of 41 goes in the repository as `double_primary.csv`.

**Addition to entry 13, 13:02 ET.** All 51 of the same-phase double
primary pairs are in survey validation: 30 in sv3 and 21 in sv1, and
**none in the main survey**. By program: 42 dark, 8 other, 1 bright.
That narrows the finding a long way and it belongs next to it everywhere
it is reported. Anyone working only with DESI's main survey is not
affected by what entry 13 describes. It also points at an explanation
the people who run the service can check quickly: the survey validation
phases were reduced more than once, and a flag that is unique per
(target, phase) in the main survey need not be unique inside a phase
that has more than one reduction behind it.

## Entry 14, 30 December 2026, 14:25 ET: entry 13 is WRONG and is withdrawn

The team that runs the service at NOIRLab answered the e-mail at 1:24 PM ET and
asked whether DESI-EDR and DESI-DR1 rows had been mixed, because DR1
re-reduced the survey validation data, so two versions of the redshift
code would sit at the same position.

They are right. `selfmeta.py` sent a search of `[["ra", lo, hi],
["dec", lo, hi]]` with **no `data_release` constraint**, so SPARCL
returned EDR rows and DR1 rows together. Each release marks its own
primary. Two rows "both marked primary in the same survey phase" were
two different reductions of the same validation data, one from each
release, which is correct behaviour and not a fault.

The test: the 41 positions re-asked with
`["data_release", "DESI-DR1", "DESI-DR1"]` added and nothing else
changed. **40 of the 41 disappear.** The one that remains,
149.156917 +1.876969, is one of the three that never shared a specid in
the first place; its two rows have exposure times 22,884 s and 20,621 s,
so they are two different spectra and nothing about it is surprising.

So entry 13's finding is withdrawn in full. The page says so, the
Discoveries app says so, and the engine claim is retracted.

**What is NOT affected, checked before writing this.** `pull_desi.py`,
which built `desi_qso.csv` and therefore the whole two-survey page, the
60,316 repeat pairs and the 198 disagreements, **does** pin
`["data_release", "DESI-DR1"]`. So does `self3.py`. Only `selfmeta.py`
was unpinned, and only entry 13 rests on it. The self-test numbers
(198 / 99 / 64, 0.328 per cent against SDSS's 0.494) stand.

**The lesson, for every SPARCL query from now on.** Always pin
`data_release`. A service that holds more than one release of the same
survey will hand you both, and a per-release flag then looks like a
contradiction. Added to the SPARCL row of the systems map.

**How this was caught.** Not by us. It was caught because the e-mail
asking the question was sent to the people who run the service instead
of the finding being published and left. About an hour between
their reply and this entry. That is the argument for writing to people.

**Addition to entry 14, 30 December 2026, 14:33 ET.** The unpinned file
`self_meta.csv` also held rows of SDSS and eBOSS, so its other counts (97
of 191 with two primaries, 56 across phases) are withdrawn too. All 191
positions were asked again with the release fixed (`dr1all.py`,
`dr1sum.py`): in 191 of 191 the two disagreeing clean quasar rows have
different exposure times, in 167 exactly one of them is primary, in 24
both are, always from different phases or programs.

15. **30 December 2026, 14:38 ET. When DESI gives one quasar two answers, which one is
    right? Written before any of these spectra is fetched.**

    Input: the 191 positions of entry 14, DESI-DR1 only, first pair of
    clean quasar rows that disagree by more than 1 per cent in (1 + z).
    Data: DESI's own co-added spectra of both observations.

    Judge: a set of average quasar shapes (weighted principal components,
    5 of them) learned from 360 main-survey quasars, 30 in each of 12
    redshift slices from 0.1 to 4.2, none of them at any of the 191
    positions. Both observations are fitted together at each of the two
    redshifts (free to move by 0.005 in (1 + z)), each observation with
    its own amplitudes. Score = chi-square at the one answer minus
    chi-square at the other.

    **The bar.** 240 other quasars, 20 per slice, get a planted false
    answer: their redshift times or divided by a ratio drawn from the
    real list of the 191. The margin is the smallest score per which at
    most 1 per cent of the planted cases above it are decided wrongly. If
    fewer than half of the planted cases pass that margin the judge is
    too weak and nothing is reported. Objects below the margin are
    "undecided" and are counted.

    **Outside check, fixed now.** 39 of the objects have a clean SDSS
    redshift, which the judge never sees. For decided objects where SDSS
    agrees with one of the two DESI answers within 1 per cent, the judge
    must pick the same one in at least 90 per cent. If it does not, the
    verdicts are not published.

    **What is reported.** How often the right answer is (a) the one from
    the longer exposure, (b) the one marked primary, where exactly one
    is. A half is what a coin gives. And the list with a verdict each.

    **What may spoil it.** The judge works in the same family as DESI's
    own fitter, so it can share its blind spots; that is why the SDSS
    check decides. The planted cases are ordinary quasars, the real ones
    were hard enough to fail once, so the true error is larger than 1 per
    cent.

### Result of entry 10, and two faults in it, 30 December 2026, 14:52 ET

856,705 galaxies matched. Two faults were found while trying to break the
result, before anything was published:

- **The control was worthless.** Only 5.0 per cent of the span was free
  for the made-up lists, so they were squeezed into the gaps. "Beaten 0
  of 500" says nothing. Fair version (gal_fair.py): slide the real ratio
  list as a whole, which keeps its crowding.
- **SDSS entries that SDSS itself flags (zWarning not 0) were in the
  run.** 16,741 of the 856,705 pairs, but 4,052 of the 6,312
  disagreements. The question was about clean entries. Clean on both
  sides: 839,964 pairs, 2,260 differ by more than 1 per cent (0.27 per
  cent), 1,631 by more than 10, 898 by more than 30.

On the clean pairs the named swaps catch 1,443, slid lists a median of
1,336 and at most 1,442 of 146 tries. That is a small excess. Only one
swap stands out by itself: H-alpha against [O II], 108 pairs where 3.4
are expected. The colour rule prefers DESI in 170 and SDSS in 399 of the
clean pairs. With the flagged ones in, it had looked like the opposite.

16. **30 December 2026, 14:52 ET. Two galaxies in one line of sight? Written before any of
    these galaxy spectra is fetched.**

    A clean disagreement need not be a mistake. If two galaxies lie
    behind each other, each survey may have measured another one, and
    both are right. Such pairs are candidates for gravitational lenses.

    Input: the 2,260 clean pairs. Data: the DESI and the SDSS spectra,
    from SPARCL.

    Test: each spectrum minus a running median. Emission score at a
    redshift: summed signal over noise at [O II], H-beta, both [O III],
    H-alpha, [N II], [S II], as far as they are in range. Absorption
    score: the match with an average red galaxy, learned from agreeing
    pairs, over 3,800 to 6,000 angstrom at rest. Both scores are turned
    into a chance by scoring the same spectrum at 400 other redshifts,
    none of them within 1 per cent of either answer or of a named line
    swap of either answer.

    A pair is "both real" if in ONE and the same spectrum both redshifts
    score higher than all 400 others (each in emission or absorption).
    One line alone never counts as a second redshift: the emission score
    must hold without its strongest line, or the line must be a resolved
    [O II] pair.

    Check by false pairs: the second redshift is swapped with that of
    another pair of the list. The number of "both real" among those is
    the expected number of false ones. If it is more than a fifth of the
    real count, nothing is claimed.

    Every candidate is then looked at in the picture and compared with
    the published lens lists before a word is said.

### Result of entry 15: the judge fails, 30 December 2026, 14:58 ET

All 191 pairs were judged. On planted false answers in ordinary quasars
it erred in 2 of 240. On the real objects it picked the same answer as
SDSS in **22 of 31, where the bar was 90 per cent**. So no verdict is
published, no list and no rate, as fixed in advance. It is not tried again
with other settings, because the SDSS answers have now been seen and
could be fitted to.

What can be learned: a judge that is nearly perfect on ordinary quasars
is right in only about seven of ten of the hard ones. The objects that
get two answers are not ordinary quasars, and an error rate measured on
ordinary ones says little about them. The same warning applies to any
quality flag that was tuned on ordinary objects.

## Entry 17, 1 January 2027, 13:02 ET: the galaxy result finished, and the one mistake it found
Entry 10's galaxy run finished on 30 December at 14:49 and was corrected at
14:52 (the worthless control and the flagged SDSS entries). It was never
published. Everything below is that run, checked again today from the saved
pairs, plus one new test.

**The numbers, reproduced today.** 856,705 galaxies measured by both surveys
within 1 arcsecond and alone inside 3; clean on both sides 839,964; **2,260
disagree by more than 1 per cent (0.27 per cent)**, against 0.35 per cent for
the quasars.

**The fingerprint, with the fair control (gal_fair.py, slide the whole ratio
list so its crowding is kept).** Named swaps catch 1,443 of the 1,941 in
span; 146 slid lists catch a median of 1,336 and at most 1,442, so none is as
good as the real list. The blanket fraction still means nothing on its own
(the galaxy ratios cover 66.5 per cent of their span), and the excess is only
about a hundred pairs. **The excess is not spread out: it is three peaks.**

| ratio | what it is | found | expected | |
|---|---|---|---|---|
| 1.7612 | [O II] 3727 read as H-alpha 6563 | **108** | 3.4 | 57 sigma |
| 1.0121 | [O III] 4959 against 5007 | 36 | 10.2 | 8.1 sigma |
| 1.3425 | [O II] against [O III] 5007 | 21 | 5.2 | 6.9 sigma |

**The big one is one-sided.** In **108 of 108** it is DESI that gives the
higher redshift, so DESI calls the line [O II] and SDSS calls it H-alpha. One
of them is wrong in every one of these galaxies.

**Which one.** The colour rule of entry 10 (written before any galaxy was
pulled, unchanged) judged 56 of the 108: **54 for the DESI value, 2 for the
SDSS value.** On all clean disagreements together it backs SDSS 394 to 160,
so it is not a rule that simply likes DESI.

**The attack, run today before the result was written anywhere (gal_oii_control.py).**
A colour rule could simply be biased towards the higher of two redshifts that
sit a factor 1.7608 apart. Measured on 40,000 agreeing galaxies whose
redshift both surveys confirm, with a false answer planted at exactly that
factor:
- false answer BELOW the truth: the rule falls for it in **1.00 per cent**;
- false answer ABOVE the truth: the rule falls for it in **27.28 per cent**.

So the bias is real and it is large, and it points the wrong way for us.
Even so it cannot produce what we see. If these galaxies were really at the
SDSS value, the rule would have picked DESI about 27 per cent of the time,
roughly 15 of 56, not 54. Working it out: P(54 of 56 for DESI) is 0.09 if the
galaxies are really at the DESI value and 2.8 times 10 to the minus 28 if
they are really at the SDSS value. **Odds of 10^26.5 to one for the DESI
value.**

**So: in 108 clean SDSS galaxy spectra, SDSS read the [O II] line as
H-alpha and put the galaxy at the wrong distance. DESI has them right.**
"Clean" means SDSS's own zWarning is 0, so nothing in the SDSS entry says
anything is amiss. Table `gal_oii_halpha.csv`, 108 rows with both redshifts,
the colour verdict and the two colours.

**What this does not show.** The 52 pairs the colours could not judge are not
counted either way. The other two peaks are not resolved this way: the
[O III] 4959/5007 pairs shift the redshift by only 1.2 per cent, which the
colours cannot see at all, so nothing is claimed about who is wrong there.
Nothing here says how often SDSS makes this mistake overall, only that it
made it in these 108 of 839,964 clean pairs; galaxies SDSS measured where
DESI never looked are not in the count.


## Entry 18, 1 January 2027, 13:28 ET: entry 17 corrected
Seen while fetching pictures for a post: one galaxy stood in the 108 twice. The 856,705 are pairs, not galaxies
(760,729 galaxies within 1.5 arcsec; the repeats are one SDSS spectrum matched to several DESI rows). One clean pair
per galaxy at random (seed 20270101): 744,668 galaxies, 2,029 disagree, real list 1,289 against a slid median of
1,189.5 and maximum 1,286, spike 104 against 3.1. The 108 pairs are 105 galaxies; the colour rule judged 54: 53 DESI,
1 SDSS. After the fact: three DESI answers lie above z = 1.635, where [O II] is outside DESI's range; the three are red
and fit SDSS. Entry 17's sentence "108 SDSS spectra are at the wrong distance" was too strong and is withdrawn:
53 SDSS errors, 4 DESI errors, 48 open. Rules from it: count objects and not pairs; a verdict covers only what was judged;
check that each survey could see the line at all.
