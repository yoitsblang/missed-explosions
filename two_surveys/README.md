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

**Ten objects, listed in [`data/decided.csv`](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/two_surveys/data/decided.csv).** The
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

## Where these ten land: the Lyman-alpha forest sample

This part is a **count, not a test**. It was made after the pairs were
already in hand, nothing about it was written down in advance, and it is
labelled that way for that reason.

A quasar above a certain distance is not only a dot in a catalogue. The
light that reaches us from it has passed through every cloud of hydrogen
in between, and each cloud bites a notch out of the blue end of its
spectrum. Read enough of those notches and you can map the hydrogen
itself. That is the Lyman-alpha forest measurement, and it is one of the
ways the expansion of the universe is measured. DESI's 2024 cosmology
paper gives the redshift span of its Lyman-alpha sample as 1.77 to 4.16.

Which quasars go in is decided by the pipeline redshift. So a
disagreement that crosses 1.77 is not a disagreement about a number. It
is a disagreement about whether the object belongs in the measurement at
all.

Counting on the same 353,152 pairs where SDSS's flag is clean:

| | number |
|---|---|
| pairs where the two surveys fall on opposite sides of z = 1.77 | **1,242** (0.35 per cent) |
| DESI's value puts it in, SDSS's does not | 533 |
| SDSS's value puts it in, DESI's does not | 709 |
| of the 1,242, sitting on a named line swap | 341 (27.5 per cent) |

The commonest named swaps among the crossings are magnesium read as
Lyman-alpha (104), oxygen two read as helium two (59) and H-alpha read as
Lyman-alpha (37).

**All ten of the objects the picture rule decided are crossings.** That
is not a selection I made; it falls out. Eight of them are SDSS entries
above redshift 4 that the imaging says are nearby galaxies. The other two
sit inside DESI's own forest range:

| object | DESI | SDSS | picture | fingerprint |
|---|---|---|---|---|
| SDSS J210200.43+000501.9 | 2.1219 | 0.3294 | resolved, model r 18.66 | H-alpha read as magnesium two |
| SDSS J134748.07+404632.6 | 1.9870 | 0.2708 | resolved, model r 17.75 | H-alpha read as magnesium two |

![The two objects inside DESI's forest range](figures/forest_two.png)

*Both objects, 29 arcseconds across, from the DESI Legacy Imaging Surveys
(NOIRLab/NSF/AURA). Each sits at the centre of its frame.*

Both are bright, both are clearly extended in the imaging, and both have
the same fingerprint: the H-alpha line of a nearby galaxy given the name
of magnesium two, which lands the object a little under redshift 2. The
error rate of the rule that decided them is 0.074 per cent, measured on
25,747 objects the two surveys agree about.

**Both can be checked by hand in a few minutes.** For
J210200.43+000501.9 the SDSS spectrum is plate 985, MJD 52431, fibre 352,
classified QSO / BROADLINE at z = 0.32938 plus or minus 0.00008. H-alpha
at that redshift lands at 6562.8 x 1.32938 = 8,725 angstrom, in the red
end of the DESI z camera. Call that peak magnesium two at 2799.1 instead
and the redshift becomes 8725 / 2799.1 - 1 = 2.117, which is 0.16 per
cent from DESI's 2.1219 - inside the 0.4 per cent the fingerprint allows.
Both DESI spectra are public:

- J210200.43+000501.9, DESI targetid 39627790022082713:
  [spectrum](https://www.legacysurvey.org/viewer/desi-spectrum/dr1/targetid39627790022082713)
- J134748.07+404632.6, DESI targetid 39633091077083046:
  [spectrum](https://www.legacysurvey.org/viewer/desi-spectrum/dr1/targetid39633091077083046)

Note what SDSS says about the first one: not a galaxy, a broad-line
quasar - but a nearby one, at 0.33, sitting in a host galaxy big enough
to see. That is exactly the object the shape rule is built to catch, and
exactly the object a redshift of 2.12 turns into something it is not.

**What this does not say.** The published forest catalogue is not
"everything above 1.77". It applies further cuts - part of the sample is
inspected by eye, there are signal-to-noise conditions, and spectra with
broad absorption are masked - and I cannot check those cuts from public
files. Passing the redshift condition is not the same as being in the
catalogue. And 1,242 crossings are not 1,242 errors: a crossing means the
two surveys disagree, not that either one is wrong. Only the two objects
in the table above are decided, and they are decided by the picture, not
by the count.

Working files: [`data/lya_crossings.csv`](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/two_surveys/data/lya_crossings.csv) (all
1,242) and [`data/lya_decided.csv`](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/two_surveys/data/lya_decided.csv) (the ten).

## Each survey against itself

Everything above needs two surveys and a position match, and a reader can
always answer: maybe the two catalogues are not looking at the same
object, or maybe one survey is simply the worse one. There is a way to
remove both objections.

**DESI observed many quasars twice.** In the file this page is built on -
every DESI DR1 quasar spectrum with `redshift_warning = 0` - **60,316
rows share a position with another row to the last decimal place**, on
56,833 distinct positions. Same object, same telescope, same pipeline,
passed clean by the same flag both times. Checked against DESI's own
fields, these are not a stacked spectrum and its parts: they are separate
observations, usually one long exposure from the dark program and one
shorter one from the bright program, each with its own redshift.

Only 130 of the 60,316 pairs give exactly the same number, so these are
two measurements and not one served twice. Then:

| | pairs | share |
|---|---|---|
| differ by more than 1 per cent in (1 + z) | 198 | 0.328 % |
| differ by more than 10 per cent | **99** | 0.164 % |
| differ by more than 30 per cent | 64 | 0.106 % |
| median difference over all 60,316 | 0.000124 | |

![Where the 198 ratios fall](figures/self_test.png)

Those three counts were computed before the rule below was written down,
and [`code/RULES.md`](code/RULES.md) entry 11 says so. What had not been
run is the fingerprint, with the same eleven lines, the same 0.4 per cent
tolerance and the same control as the rest of this page:

- **66 of the 198 (33.3 per cent) sit on a named line swap.** Of the 99
  serious ones, 60 (60.6 per cent). Of the 64 worst, 37 (57.8 per cent).
- **Control: 500 made-up sets of 54 ratios catch a median of 1 and at
  most 10. The real list catches 66. Beaten 0 times in 500.**
- Commonest: C IV read as Lyman-alpha (22), H-alpha read as magnesium
  two (17), oxygen two read as helium two (9).
- The disagreements are not piled in one corner of the sky. Across the
  five bands of right ascension that hold 88 per cent of the repeats, the
  rate runs from 2.9 to 4.3 per thousand.

**Why this test is worth more than the rest of the page.** There is no
position match to doubt and no second pipeline to blame. One survey,
handed the same quasar twice, returns two answers that differ by a factor
for 99 objects - and marks both of them clean. Whatever a goodness-of-fit
flag is measuring, it is not whether the line was given the right name.

### The same test on SDSS

Everything above would be unfair if it stopped here, because the page
would have measured one survey and left the other alone. So the identical
test was run on SDSS: its repeat quasar spectra, paired the same way, the
same thresholds, the same eleven lines, the same tolerance, the same 500
made-up control sets. SDSS names its objects with an identifier instead of
a position, which is the one unavoidable difference; it was written down
in [`code/RULES.md`](code/RULES.md) before any SDSS number was computed,
along with a promise that no outcome would get a softer word than another.

| | DESI DR1 | SDSS DR18 |
|---|---|---|
| repeat quasar spectra | 60,316 pairs, 56,833 positions | 212,243 pairs, 121,086 objects |
| exactly the same redshift | 130 (0.22 %) | 105 (0.05 %) |
| **differ by more than 1 %** | **198 (0.328 %)** | **1,048 (0.494 %)** |
| differ by more than 10 % | 99 (0.164 %) | 542 (0.255 %) |
| differ by more than 30 % | 64 (0.106 %) | 335 (0.158 %) |
| median difference | 0.000124 | 0.000237 |
| of the >1 % ones, on a named swap | 66 (33.3 %) | 224 (21.4 %) |
| of the >10 % ones, on a named swap | 60 (60.6 %) | 206 (38.0 %) |
| control beaten | 0 of 500 | 0 of 500 |

![Both surveys in the same ratio space](figures/both_self.png)

**The two rates are the same size.** SDSS disagrees with itself about one
and a half times as often as DESI does, at every threshold. The shape is
the same too: 40.9 per cent of DESI's disagreements and 40.7 per cent of
SDSS's are between 1 and 2 per cent, which is ordinary measuring noise
just over the threshold, and both surveys then pile up at the same two
ratios - 1.27 and 2.30, carbon four read as Lyman-alpha and magnesium two
read as Lyman-alpha. In both
surveys the disagreements sit on named line swaps far more often than any
made-up control can manage, and in neither does the clean flag catch them.

So this is not a fault of one survey. Handing a spectrum to a redshift
pipeline and asking which line is which is a step that fails for roughly
three to five objects in a thousand, in both of the two largest surveys
there are, with the answer still marked clean. The ten objects earlier on
this page are examples of that step failing, not of one team being worse
than another.

One thing SDSS can say that DESI cannot. SDSS took its spectra with two
different spectrographs - the original one and the later BOSS one - and
its files name which. Splitting the pairs by that:

| | pairs | differ >1 % | >10 % |
|---|---|---|---|
| both spectra from the same spectrograph | 178,465 | 519 (0.291 %) | 362 (0.203 %) |
| one spectrum from each | 33,778 | **529 (1.566 %)** | 180 (0.533 %) |

A quasar observed twice on the same instrument disagrees with itself 0.291
per cent of the time. A quasar observed once on each instrument disagrees
1.566 per cent of the time - **five times as often** - with a median 684
days between the two observations. Both halves are one survey and one
pipeline, so no difference between teams can explain it. Comparing two
different instruments is exactly what a two-survey comparison does on
every object, which is a plain reason to expect the rate in the main part
of this page to sit nearer the higher figure.

A fault worth naming, because it nearly went out. The first time the SDSS
half was run it reported 7.4 per cent, twenty-two times DESI's rate, and
that would have been the headline. It was wrong. SDSS identifies an object
with a 19-digit number, the script read the file with a routine that turns
every column into a floating point number, and that kind of number keeps
only about 16 digits - so neighbouring objects were rounded onto the same
identifier and glued into "repeats" that were two different quasars. It
was caught because a second check, written to split the pairs by
spectrograph, read the identifier as a whole number and returned 519 and
529, which add to 1,048 and not to 16,961. Nothing was published or posted
from the wrong figure. Anyone repeating this should never let a catalogue
identifier longer than 15 digits pass through a floating point number.

### Withdrawn: "for 41 of them, both answers are marked as the good one"

For about an hour and a half on 30 December 2026 this section said that
for 41 objects the SPARCL service marks two contradictory redshifts as
the primary one, inside one survey phase and one program. **That was our
mistake, and it is withdrawn.**

Our query did not say which data release it wanted. The service holds two
of them, DESI-EDR and DESI-DR1. DR1 reduced the survey validation data
again, so the same spectra came back twice, once from each release, and
each release had marked its own primary. That is how it should be. The
team that runs the service pointed this out when we asked them, and we
thank them for it.

The same 41 positions asked again for DESI-DR1 alone: 40 of the 41
disappear. The one left (149.156917 +1.876969) has two spectra with two
different exposure times, and nothing about it is odd.

**What still stands.** The list of 60,316 repeats and the 198
disagreements was built from DESI-DR1 alone from the start. To be sure,
all the positions of the 198 (191 of them, some hold more than one pair)
were asked again with the release fixed:

| DESI-DR1 only, clean quasar rows | positions |
|---|---|
| the two disagreeing rows have different exposure times, so they are two observations | **191 of 191** |
| one of the two is marked primary | 167 |
| both are marked primary, and they come from different phases or programs | 24 |

So for 167 of 191 there is one published answer and one that is not, and
for 24 there is one from each program or phase. The 99 serious ones are
therefore not 99 wrong published redshifts.

The new answers are in [`data/self_meta_dr1.csv`](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/two_surveys/data/self_meta_dr1.csv),
made by [`code/dr1all.py`](code/dr1all.py) and counted by
[`code/dr1sum.py`](code/dr1sum.py). `data/double_primary.csv`,
`data/self_meta.csv` and `code/selfmeta.py` are the faulty ones. They stay
here so that the mistake can be followed, and should not be used. The log
is in [`code/RULES.md`](code/RULES.md), entries 13 and 14.

### On the objects that do have a single primary, is it the right one?

The comparison below was made on the 33 objects that have one published
row, one unpublished row and a clean SDSS spectrum. That is a subset
picked by those conditions, not a sample of the 198.

Of the 198 disagreeing repeats, 39 also have a clean SDSS quasar spectrum
within 1 arcsecond, alone inside 3; 33 of those have both a published and
an unpublished DESI row. For each, which DESI value is SDSS nearer to?

| | objects |
|---|---|
| SDSS is nearer **the published value** | **20** |
| SDSS is nearer the observation DESI did not publish | **13** |

Twenty out of thirty-three. For a coin toss that is p = 0.30 - **no
better than chance.** Median exposure was 1,748 seconds for the published
row and 1,150 for the other, so the longer exposure is not winning. The
pre-registration said what each outcome would mean before the count was
made, and this is the middle one: on the objects where DESI disagrees
with itself, its choice of which answer to publish carries no visible
information, and for about four in ten of them the published number is
the one an independent survey contradicts.

The sharpest single case: a quasar DESI publishes at z = 1.0041 whose
other DESI observation and SDSS both put near 2.63 - 44.8 per cent away.

**What this does not show.** SDSS is not the truth; it is a second
opinion, and in 6 of the 39 it agrees with neither DESI value. 33 objects
is a small number and the 20-to-13 split would move with a few more. And
objects chosen for a second observation are not a random sample of the
survey, so none of these rates can be read as a rate for DESI as a whole.

### Five of them decided by their shape

The self-test says two answers exist; it does not say which is right. The
picture rule from earlier on this page can say, for the ones it was
validated on. The rule, its thresholds, its 0.074 per cent error rate and
the redshift window it was measured in were all fixed in
[`code/RULES.md`](code/RULES.md) entries 9 and 12 before any image was
fetched, and entry 12 set the bar in advance: fewer than five decided
objects and the answer is "too few to say".

Of the 1,246 self-disagreements, 58 lie inside the window the rule was
validated in - one redshift above 1.5 and the other below 0.5 - which is
36 SDSS and 22 DESI. Of those 58: 3 have no primary photometric object
within 1 arcsecond, none are crowded, 40 are not resolved by the rule,
10 are resolved but fainter than r = 19.5. **Five are decided.**

![The five decided objects](figures/decided_five.png)

Five is exactly the bar, so this is reported as weak and no rate is
claimed from it. Two honest notes a reader can check in the pictures
above. Two of the five are only just over the resolved threshold
(psfMag_r - modelMag_r of 0.45 and 0.42 against a cut of 0.3). The
fifth, at 219.971886 +0.499906, sits on a bright-star bleed trail, which
the rule was never tested against; it is kept because the rule is the
rule, and flagged here because the picture shows it.

All five are the same mistake: hydrogen-alpha, the strongest line in a
nearby galaxy, taken for an ultraviolet line - twice for Lyman-alpha and
three times for magnesium two. Entry 12 said in advance that if the
decided objects did not spread across the fingerprint the result would be
called narrow. It is narrow, and that is the call.

The clearest single case needs no statistics: at 340.306440 -1.352457
there is a large, bright elliptical galaxy, r = 16.22, which SDSS
measured twice and recorded at z = 0.0581 and at z = 4.7232, both with a
clean flag. It publishes the 0.0581. The same is true of the other SDSS
case. So on the two SDSS objects the rule decides, SDSS keeps the right
one both times.

List: [`data/self_decided.csv`](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/two_surveys/data/self_decided.csv). Code:
[`code/selfphoto.py`](code/selfphoto.py).

Files: [`data/self_disagree.csv`](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/two_surveys/data/self_disagree.csv) (all 198 DESI),
[`data/sdss_self_disagree.csv`](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/two_surveys/data/sdss_self_disagree.csv) (all 1,048
SDSS), [`data/self_vs_sdss.csv`](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/two_surveys/data/self_vs_sdss.csv),
[`data/self_primary.csv`](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/two_surveys/data/self_primary.csv). Code:
[`code/self.py`](code/self.py), [`code/self_sdss.py`](code/self_sdss.py).

## The same test on 760,729 galaxies, and one mistake it caught

> **Corrected on 1 January 2027, 1:30 PM ET, half an hour after this section
> first went up.** It said that 108 SDSS spectra were wrong and that DESI had
> all 108 right. Two things were wrong with that. Some galaxies were measured
> more than once and had been counted more than once: the 108 pairs are 105
> galaxies. And the verdict was stretched over all of them, although the
> colours had decided only about half, and in four galaxies the evidence
> points the other way: there DESI is the one that is wrong. The text below
> is the corrected one.

Everything above is quasars. Galaxies were pulled next, and the test was
written down before a single one was fetched, including the warning that it
would probably fail: a galaxy's named lines span a factor of 1.8 in
wavelength where a quasar's span a factor of 5, so the ratios crowd, and two
thirds of any galaxy disagreement would land on some named swap for nothing.
That warning was right, and it is why the blanket number is not quoted here.

**The sample.** 14.7 million DESI galaxy redshifts against 2,790,220 SDSS
galaxy spectra, matched within 1 arcsecond and alone inside 3, give 856,705
pairs of measurements of **760,729 different galaxies**. 744,668 of them have
a pair that is clean on both sides. Taking one such pair per galaxy, drawn at
random, **2,029 disagree by more than 1 per cent** (0.27 per cent, a little
better than the quasars' 0.35).

**The control.** The whole list of real line ratios is slid sideways, which
keeps its crowding. The real list catches 1,289 disagreements; 146 slid
copies catch a median of 1,189 and at most 1,286. A real excess of about a
hundred, and it is not spread out. It is three spikes.

![Where the clean galaxy disagreements sit](figures/gal_fingerprint.png)

| ratio of the two answers | what that is | found | expected | |
|---|---|---|---|---|
| 1.7612 | [O II] 3727 against H-alpha 6563 | **104** | 3.1 | 57 sigma |
| 1.0121 | [O III] 4959 against [O III] 5007 | 30 | 8.4 | 7.4 sigma |
| 1.3425 | [O II] against [O III] 5007 | 21 | 4.4 | 7.9 sigma |

(With every clean pair kept instead of one per galaxy, the big spike holds
108 pairs of 105 galaxies. The list below has all 105.)

### Who is wrong

In all 105, DESI gives the higher redshift: it has the answer that goes with
[O II], and SDSS the one that goes with H-alpha. One of the two is wrong each
time. Three things can say which.

| | galaxies |
|---|---|
| the galaxy's own colours fit DESI's answer | **53** |
| the colours fit SDSS's answer | 1 |
| DESI's answer would put [O II] outside the range DESI can see | 3 |
| not decided | 48 |

**The colours.** The rule was written down before any galaxy was pulled: build
the track of g-r and r-i against redshift from the galaxies the two surveys
agree on, then ask which of the two answers the galaxy's colours fit. It works
up to redshift 1.2 and judged 54 of the 105. Across all clean disagreements
(one pair per galaxy) it backs SDSS 361 to 158, so it does not simply like DESI.

**The attack on it.** A colour track could prefer the higher of two redshifts
a factor 1.76 apart. So a false answer was planted at exactly that factor in
40,000 galaxies whose redshift both surveys confirm. The rule falls for a
false answer below the truth 1.00 per cent of the time, and for one above it
27.28 per cent of the time. That bias is real and points against us. If all
54 were really at the SDSS value, it would have picked DESI about 15 times,
not 53.

**The three out of reach.** DESI's spectra end at 9,824 angstroms, so it
cannot see [O II] above redshift 1.635. Three of its answers lie above that.
All three galaxies are red, which a galaxy at redshift 0.51 is and a faint
blue star-forming one is not, and for one of them DESI's own second
measurement gives 0.513, the same as SDSS. This check was thought of after
the list was in hand, so it is a correction and not a test.

**So: in 53 clean SDSS galaxy spectra [O II] was read as H-alpha and the
galaxy was placed far too close. In four galaxies it is DESI that is wrong.
48 stay open.** Most of the 48 are beyond redshift 1.2, where the colour track
ends. Clean means that the survey's own warning flag is zero.

Files: [data/gal_oii_halpha.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/two_surveys/data/gal_oii_halpha.csv)
- all 105, with both redshifts, the two colours, who is right and what decided it.
Code: [code/gal.py](code/gal.py), [code/onepergal.py](code/onepergal.py),
[code/gal_fair.py](code/gal_fair.py), [code/gal_colour.py](code/gal_colour.py),
[code/gal_oii_control.py](code/gal_oii_control.py), [code/gal_out2.py](code/gal_out2.py).

**This mistake is not a new idea.** A single emission line that could be
[O II] or H-alpha is one of the oldest known traps in redshift work, with
papers devoted to it since the Canada-France Redshift Survey in 1995 and the
DEEP2 survey in 2007. What is new here is the list.

**What it does not show.** The other two spikes are not settled: an [O III]
4959-against-5007 mix-up moves the redshift by 1.2 per cent, which no colour
can see. And this is not a rate for either survey.

## The list

[`data/disagree_list.csv`](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/two_surveys/data/disagree_list.csv) - all 2,675, sorted by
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
