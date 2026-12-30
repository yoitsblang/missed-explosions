# 353,062 quasars measured twice: where the two surveys disagree, and why

Two sky surveys, DESI and SDSS, have both measured the distance of the
same 353,062 quasars. They agree almost always. **2,675 times they do
not, and 1,239 of those are not small differences but completely
different answers.**

This page says how often that happens, which objects they are, and -
for nearly half of the serious cases - exactly which mistake was made.
It also asks whether the surveys' own quality flags catch any of it. They
catch a great deal, 46 times more often than chance, **and they still
leave 1,343 serious disagreements standing with both flags clean, with
exactly the same mix of mistakes in them.** And for ten objects the
imaging settles the argument outright: eight of them sit in SDSS's
catalogue at redshift 4 to 6.6 and are plainly nearby galaxies.

It also contains a failure. The question that started this was whether a
telescope's own camera seams were to blame. They are not, and the test
that shows they are not is on this page too, because a negative answer
that took real work is worth as much as a positive one.

![The seam test](figures/seam_test.png)

## Why we asked about camera seams

Every big spectrograph takes a spectrum with more than one camera at once
and glues the pieces together. DESI uses three, SDSS splits its light in
two. At the seams the noise changes and a small step can appear that
belongs to the instrument and not to the sky.

A distance is read by sliding template spectra along until their features
sit on the features in the data. A step in the data is itself a feature.
So a template whose strongest edge lands exactly on a seam could be
rewarded for the instrument instead of for anything real.

We came to this the hard way. On [our page about wrong quasar
distances](../quasar_distances/README.md) there is one object, WEE 34,
where our best single piece of evidence turned out to be a step at
5,740 angstrom - exactly where DESI's blue and red cameras meet. A reader
pointed out that our reading of it was wrong. He was right, and that page
now says so. But if a seam can fool a careful person looking at one
spectrum, what does it do to a program fitting twenty million?

## The answer: nothing we can see

Everything below was written down before the data were pulled, in
[the log](code/RULES.md), with times.

**First we looked for the sharpest possible version.** If a template edge
on a seam pulls objects to one exact distance, SDSS's catalogue must
spike at a short list of redshifts and nowhere else. It does not. No
narrow spike at any predicted value, in quasars or galaxies, and none
when the two SDSS spectrographs - whose seams are at different
wavelengths - are each tested against their own. Planting extra objects
into single bins shows the test is sharp: a pile-up as small as 0.007 to
0.03 percent of the quasar survey would have been caught.

**Then we found our own test was too narrow.** A seam is not a line, it
is an overlap 270 angstrom wide, which in redshift is a band of 0.07 to
0.10. A real effect would be a broad bump, and a broad bump cannot be
told apart from real clustering of galaxies. So we replaced the test.

**The replacement: let the two surveys check each other.** Two
instruments, two different seams, the same quasars. If seams cause
errors, the disagreements must follow the seams.

The first run looked like a hit - disagreements were about 1.5 times more
common when a feature sat in a seam, 6.8 sigma for DESI and 10.6 for
SDSS. It was an illusion. That control did not go through the same steps
as the test. Rebuilt so that 200 made-up seam positions run through the
identical code, the real seams are beaten by 40 of 200 controls for DESI
and 18 of 200 for SDSS. Nothing.

The picture at the top settles it. It plots the disagreement rate against
where the quasar's carbon line actually falls. A seam would make a step
inside the shaded band and a drop outside it. Instead the rate climbs
smoothly from 0.3 percent to about 4 percent straight through both seams
and keeps climbing past the far edge. **The cause is redshift, not the
instrument.** The idea is dropped.

## What the disagreements actually are

![The swap fingerprint](figures/swaps.png)

When a program puts the wrong name on a line, it leaves a fingerprint.
If one survey calls a feature Lyman alpha and the other calls the same
feature carbon IV, the two distances are not random: the ratio of
(1 + one distance) to (1 + the other) is exactly the ratio of those two
line wavelengths, 1.2746, and it is the same number every time.

So we took every disagreeing pair and asked which ratio it sits on.

| | |
|---|---|
| Quasars measured by both surveys | 353,062 |
| Disagree by more than 1 percent | 2,675 (0.76 %) |
| Disagree by more than 10 percent | 1,239 |
| Of those, sitting exactly on a line-swap ratio | **568 (45.8 %)** |
| Of those differing by more than 30 percent | 51.6 % |

The control: 500 made-up sets of the same number of ratios, none of them
a real line pair, catch 25 pairs between them on average and at most 145.
The real list of line ratios catches 600.

### The named mistakes, and who made them

A bluer line name gives a larger distance, so the fingerprint also says
which survey went wrong.

| The two lines confused | Serious cases | Who gives the larger distance |
|---|---|---|
| Carbon IV read as Lyman alpha | 135 | SDSS, in 128 of 135 (95 %) |
| Magnesium II read as Lyman alpha | 115 | SDSS, in 106 of 115 (92 %) |
| Hydrogen alpha read as [O III] | 63 | **DESI**, in 62 of 63 (98 %) |
| [O II] read as helium II | 59 | SDSS, in 36 of 59 (61 %) |
| Hydrogen alpha read as Lyman alpha | 21 | SDSS, in 21 of 21 |
| [O III] read as magnesium II | 19 | SDSS, in 18 of 19 (95 %) |
| Carbon III] read as carbon IV | 23 | SDSS, in 13 of 23 |

Two different failures, pointing opposite ways:

- **SDSS, at large distances.** It reads a redder line as Lyman alpha and
  places the quasar much too far away. This is the bulk of the problem:
  of all 1,239 serious disagreements, SDSS gives the larger distance in
  915 (74 percent).
- **DESI, at small distances.** In a smaller but very clean group it
  reads hydrogen alpha as [O III] and places the quasar too far away.
  63 cases, and it is DESI 62 times out of 63.

Neither of these is a new idea - both surveys know that line confusion is
their main catastrophic failure, and it is discussed in Redrock's own
paper and in DESI's sample papers. What is here is the measurement: how
many, which lines, which survey, and the list of objects.

## One case you can check with your eyes

The fingerprint is a statistic, so here is one object where it comes out
whole.

**SDSS J134748.07+404632.6**, at right ascension 206.950272, declination
+40.775736.

![The host galaxy of J134748.07+404632.6](figures/j1347_host.jpg)

*Picture: DESI Legacy Imaging Surveys, NOIRLab/NSF/AURA. The field is
30 arcseconds across.*

- SDSS says it is at redshift 0.2708, a broad-line active galaxy, and
  flags it clean.
- DESI says it is at redshift 1.987, and flags it clean too.
- The fingerprint says: hydrogen alpha read as magnesium two.

Work it through. At SDSS's redshift, hydrogen alpha, whose rest
wavelength is 6,562.8 angstrom, arrives at 8,340 angstrom. Call that
line magnesium two instead, rest wavelength 2,799.1 angstrom, and you
get a redshift of **1.979**. DESI reports 1.987. That is a quarter of a
percent away, which is the measuring noise.

Now look at the picture. SDSS's own imaging calls this object extended,
not a point: its model magnitude in red light is 17.75 and its
point-source magnitude is 18.35, a difference of 0.6 magnitudes, and the
fuzz around the bright middle is plainly there. A quasar at redshift
1.987 is roughly eleven billion light-years away; its host galaxy is not
resolved from the ground, and it would not be this bright. A galaxy at
redshift 0.27 looks exactly like this.

So on this one object the nearer answer is almost certainly the right
one, the fingerprint names the exact mistake, and both surveys' quality
flags are green. Nothing here required a new observation. It required
noticing that the two numbers stand in the ratio of two wavelengths.

## Does the quality flag catch them? Partly, and not selectively

Everything above was measured on spectra that both surveys call good.
That raises the obvious question, so on 30 December we went back and
asked it properly: both surveys ship a quality flag with every redshift,
and everybody who builds a sample cuts on it. **Does the flag catch
this?**

The first pull of the SDSS side had already thrown away the flagged
spectra, which would have made the question answer itself. So the whole
SDSS quasar sample was pulled again, flagged spectra included:
**1,105,286 spectra, of which 753,228 carry a clean flag**. Matched
against the same clean DESI quasars, that gives **370,406 pairs**:
353,152 where SDSS says its redshift is fine, and 17,254 where SDSS has
already raised a hand. The clean half comes out within 0.03 percent of
the 353,062 used above, so nothing about the sample changed.

![What a quality cut removes and what it leaves](figures/flag_test.png)

**The flag works, and it works well.** Among the spectra SDSS flags, 17.4
percent disagree with DESI by more than 10 percent, against 0.38 percent
among the clean ones. That is a factor of 46. Nobody should ignore that
flag.

**And it still leaves a third of the problem standing.** Of all 4,340
serious disagreements in the matched set, **1,343 - 30.9 percent -
survive with both surveys' flags clean.** At the one-percent level it is
2,790 of 6,722, which is 41.5 percent.

| Disagreement | Flag says fine | Flag says look again | How much worse | Serious cases a flag cut leaves |
|---|---|---|---|---|
| more than 1 % | 2,790 of 353,152 (0.790 %) | 3,932 of 17,254 (22.8 %) | 29 times | 2,790 of 6,722 (41.5 %) |
| more than 10 % | 1,343 of 353,152 (0.380 %) | 2,997 of 17,254 (17.4 %) | 46 times | 1,343 of 4,340 (30.9 %) |
| more than 30 % | 858 of 353,152 (0.243 %) | 1,670 of 17,254 (9.68 %) | 40 times | 858 of 2,528 (33.9 %) |

The part that matters most is the part the flag cannot help with. Run the
line-swap fingerprint separately inside each half:

- flag says fine: **621 of 1,343 serious cases sit on a line ratio, 46.2
  percent** (95 % interval 43.6 to 48.9)
- flag says look again: 1,296 of 2,997, **43.2 percent** (41.5 to 45.0)

Those two numbers are the same. So are the directions: DESI gives the
larger distance in 24 percent of serious cases on both sides. The flag
removes a great many bad spectra, but among the ones it passes, the mix
of mistakes is unchanged.

That is what you would expect, and it is worth saying out loud. A quality
flag measures how well the fitted model matches the data. A line swap
matches the data beautifully - that is the whole problem. The wrong line
sits exactly on a real, strong, well-shaped emission peak, the fit is
excellent, and the flag has nothing to complain about. **A
goodness-of-fit flag is blind to line confusion by construction, and here
is the number that shows it.**

Both chance controls were run again inside each half, the same way: 500
made-up sets of 54 ratios, drawn over the same range, with any fake that
lands on a real line ratio thrown out. In the clean half they catch 55
cases on average and 178 at worst, against 621 real. In the flagged half,
159 on average and 435 at worst, against 1,296. Neither set was beaten
once in 500 tries.

The rules for this test, including the correction after we noticed the
first version of the question answered itself, are entries 7 and 8 in
[`code/RULES.md`](code/RULES.md), written before any of these numbers
existed.

## Which survey is wrong? For ten of them the picture says

Everything above says the two surveys disagree and names the mistake. It
does not say who made it. For a small number, the imaging does.

The physics is simple. A quasar at redshift above 1.5 is so far away
that its host galaxy cannot be told apart from the bright middle in a
ground-based picture: it is a point of light. A galaxy at redshift below
0.5 that is bright enough to have a spectrum is a visible smudge. So the
shape of the object votes for one of the two redshifts.

The rule was written down before the imaging was pulled (entry 9 in
[`code/RULES.md`](code/RULES.md)) and it never sees a redshift or a
survey name - only SDSS's `type`, `psfMag_r` and `modelMag_r`. Resolved
means type 3 and `psfMag_r - modelMag_r` greater than 0.3. Point means
type 6, or that difference below 0.1.

**Half the rule works and half of it fails, and the controls said so
before the answers were read.**

| Direction | Control | Error rate |
|---|---|---|
| resolved and brighter than 19.5 means the **far** value is wrong | pairs that AGREE at z > 1.5 and are that bright | **19 of 25,747 = 0.074 %** |
| point and fainter than 18.0 means the **near** value is wrong | pairs that AGREE at z < 0.5 and are that faint | 5,087 of 9,718 = **52 %** |

The second half is useless: more than half of the real low-redshift
quasars look like points at that depth, so "it is a point" says nothing.
That half of the test is dead and its 141 would-be verdicts are thrown
away. The first half is as sharp as a test gets: a bright resolved
object is essentially never a real quasar above redshift 1.5.

So the only verdicts kept are the ones the working half gives.

![Ten quasars the picture decides](figures/decided.png)

**Ten objects, listed in [`data/decided.csv`](data/decided.csv).** The
control's error rate predicts 0.3 of them by chance. Eight are in SDSS's
catalogue at redshift 4.02 to 6.59 and are plainly resolved galaxies;
DESI puts them at 0.06 to 0.40, and in seven of the eight the ratio is
exactly hydrogen alpha read as Lyman alpha. Two are the other way round:
DESI has them near redshift 2 and SDSS near 0.3, with hydrogen alpha read
as magnesium two, and the picture backs SDSS.

Above redshift 3 the control is cleaner still: 0 of 1,894 agreeing pairs
are called resolved, and 8 disagreeing ones are.

Every one of the ten is a single object in the imaging, not a blend: a
search of SDSS's photometric catalogue within 4.8 arcseconds finds
exactly one object brighter than r = 22 for nine of them, and for the
tenth a second galaxy 3.5 arcseconds away, outside either survey's
fibre.

**Credit, and what is new here.** For redshifts above 5 this kind of
mistake is already documented: Jha, Harikumar and Wadadekar
([arXiv:2609.08290](https://arxiv.org/abs/2609.08290), 2026) went through
the SDSS DR16 z > 5 quasar catalogue and found **125 low-redshift
interlopers by eye**, 11 through hydrogen alpha and 114 through
magnesium two. Their paper publishes a count and one example, not a list,
so I cannot say which of my six objects above redshift 5 are among their
125; the safe assumption is that most are. What this page adds is a rule
instead of an eye - with a measured error rate of 0.074 per cent, which
their visual pass does not quote - two objects below redshift 5, which
their sample excludes, and two errors on the DESI side, which nobody has
looked for this way.

## The list

[`data/disagree_list.csv`](data/disagree_list.csv) - all 2,675, sorted by
how badly the two disagree. Columns: position, DESI's distance, SDSS's
distance, the size of the difference, the pair of lines the fingerprint
names (blank where no ratio fits), and which survey gives the larger
value.

Anyone using either catalogue can check an object against this list. A
single new spectrum, or a careful look at an existing one, settles each
case.

## What this does not show

- It does not say which survey is right in any single case. The
  fingerprint says which lines were confused and which survey chose the
  bluer name; it does not prove the other one is correct.
- Over half the serious disagreements fit no line ratio at all. Those are
  still unexplained.
- Pairs that agree can still be wrong in the same way twice. This method
  is blind to that.
- Only quasars. Galaxies and stars were not tested this way.

## How it was done, and with whose data

- **DESI DR1** quasar redshifts through SPARCL (NOIRLab Astro Data Lab),
  1,702,694 objects with `redshift_warning = 0`.
- **SDSS DR18** quasar redshifts through the public SkyServer query
  service, 751,762 objects with `zWarning = 0` and `sciencePrimary = 1`.
- Matched within 1 arcsecond, and only where the match is the only object
  within 3 arcseconds on both sides.
- Line confusion as a failure mode of redshift fitting is described by
  the DESI collaboration (Redrock, 2026, and the DESI sample papers) and
  a worked example is *Low-redshift Interlopers in the SDSS DR16 z > 5
  Quasar Catalog* (2026). The credit for the mechanism is theirs.
- The reader whose correction started this gets the credit for it; he is
  not named here without his agreement.
- Code in [`code/`](code/), rules and the full log, including both
  mistakes we made along the way, in [`code/RULES.md`](code/RULES.md).

---
*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
