# 240 quasars whose published distance is wrong

Quasars are the brightest lasting lights in the universe: giant black holes swallowing gas. Their distance is read from the colours in their light. Every gas has its own colours, and the farther away a quasar is, the more the growing universe has stretched them toward red. But if one line is mistaken for another, the quasar lands billions of light-years away from its true place, and the mistake is copied from list to list for decades.

NASA's space telescope SPHEREx has photographed the whole sky in 102 infrared colours. In them I can see the strongest line of hydrogen in nearly every bright quasar. That is a second, independent reading, so I used it to check the lists.

**Result: 240 quasars in the Milliquas catalogue have a wrong distance, and 21 more probably do. For 124 of the 240 I found the right distance from a normal spectrum nowhere. The databases still show the wrong value for most of them: NASA's NED for 203 of the 240, SIMBAD in Strasbourg for 95 (29 December 2026).**

*Corrected on 29 December 2026: the first version said 125 and did not mention SIMBAD. SIMBAD already shows a rough value from ESA's Gaia for many of these quasars, and it is right for 68 of the 124. See "Who knew it before".*

![The same rows in two orders](two_orders.jpg)

*Both pictures are made of the same 240 rows, one row for each quasar. Only the order is different. On the left they are sorted by the published distance, and the hydrogen light (orange) is scattered. On the right they are sorted by the new distance, and it falls into one line. The fainter blue lines beside it are other gases: hydrogen again, helium and magnesium. They fall into line too. No row was shifted or changed.*

## The biggest jumps

| Quasar | Published redshift | New | Light travelled, old (billion years) | New | Source of the old value |
|---|---|---|---|---|---|
| Q 0153-520 | 0.19 | **1.83** | 2.3 | **10.0** | Savage, Bolton 1979 |
| Q 0149-510 (#2) | 0.29 | **1.94** | 3.3 | **10.2** | Savage, Bolton 1979 |
| Q 0149-505 | 0.31 | **2.03** | 3.5 | **10.3** | Savage, Bolton 1979 |
| 2MASSi J0136478-375002 | 1.9 | **0.29** | 10.1 | **3.3** | Iovino, Clowes, Shaver 1996 |
| CT 282 | 0.315 | **2.02** | 3.6 | **10.3** | Campusano 1991 |
| Q 0104-361 | 0.34 | **2.09** | 3.8 | **10.4** | Savage and others 1984 |
| Q 2214-212 | 0.34 | **2.06** | 3.8 | **10.3** | Savage, Bolton 1979 |
| Q 0112-325 | 0.38 | **2.18** | 4.1 | **10.5** | Savage and others 1984 |
| Q 0213-492 | 0.4 | **1.79** | 4.3 | **9.9** | Savage, Bolton 1979 |
| LAMOSTJ171208.13+131329.3 | 0.556 | **2.56** | 5.4 | **11.0** | LAMOST survey |
| Q 0141-4155B | 1.34 | **0.29** | 8.9 | **3.3** | Drinkwater 1987, thesis |
| Q 0041-4024 | 2.14 | **0.49** | 10.4 | **5.0** | Iovino, Clowes, Shaver 1996 |

All of them are in [corrected_quasars.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/quasar_distances/corrected_quasars.csv).

**New, 1 January 2027:** I have now compared [the whole catalogue with the SDSS and DESI surveys](whole_catalogue/README.md), not only suspects. That gives 544 more corrections, a list of every difference, and new spectra for 21,561 of the 66,026 unproven candidates.

**If you use Milliquas version 8:** [milliquas_update.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/quasar_distances/milliquas_update.csv) is the short form for replacing the old values: name, position, old and new redshift, and what the new one rests on. It holds the 239 settled cases. WEE 34 and the 21 "probably wrong" ones are left out.

![Five examples](examples.jpg)

*Five examples. Blue: the light in SPHEREx. Grey dashes: where the lines should be if the published distance were right. Orange: where they should be at the new distance.*

## First the good news: the big lists are mostly right

I took 460 bright quasars by chance, evenly spread in distance. SPHEREx gave a clear answer for 170. **In all 170 the catalogue is right.** Two of them looked wrong at first, but both were mistakes of my program (one glitch at the edge of a detector, one single bad point). So a wrong distance is rare among bright quasars.

The wrong ones sit in a few old lists. I found the suspects by comparing the catalogue with rough distances that others had worked out from the colours seen by the Gaia and WISE satellites (the Quaia catalogue). Then SPHEREx decided.

| Source of the published value | Its quasars in this check | Suspects decided by SPHEREx | Proven wrong |
|---|---|---|---|
| Iovino, Clowes, Shaver 1996 | 129 | 56 | **51** |
| Drinkwater 1987, thesis | 178 | 50 | **42** |
| LAMOST survey | 4167 | 63 | **28** |
| Savage and others 1984 | 58 | 27 | **24** |
| Savage, Bolton 1979 | 42 | 22 | **20** |
| 2QZ and 6QZ surveys | 1739 | 25 | **8** |
| Calán-Tololo survey, Maza and others 1994 | 144 | 9 | **7** |
| 6dF Galaxy Survey | 152 | 9 | **5** |
| Hazard, unpublished list | 20 | 4 | **4** |
| Goldschmidt and others 1999 (Edinburgh) | 15 | 3 | **3** |

In the 1970s to 1990s many quasars were found with a thin glass prism in front of a wide telescope. It draws every star on a photographic plate as a tiny rainbow, thousands at once. The authors knew that these distances were estimates, and some called their quasars candidates. Most of the good ones were measured again later and left these lists. What remained was rarely looked at again.

## How sure is this?

- **The rules came first.** Method and limits were written down before the suspects were measured. Every later change is in [the log](code/RULES.md), with its time and reason.
- **Healthy quasars.** 391 bright and 120 faint quasars with a good distance had to compete against ten wrong distances each. A wrong one passed my limit in 3 of 5,110 cases.
- **Real spectra.** After my test was finished I asked the two big modern surveys, Sloan (Data Release 20) and DESI (Data Release 1). They have a spectrum of 106 of the 261. **105 of 106 agree with my new distance**, typically to 0.2 percent. The odd one is WEE 34, and it is now openly unsettled. DESI's program says 0.532 and calls it a galaxy; a reader of an earlier version of this page reads the same spectrum as a galaxy at 0.1443. I do not think that spectrum settles it either way, because its strongest feature, the step near 5,740 angstrom, sits exactly where DESI's blue and red cameras meet, and a step there cannot be trusted on its own. What does stand: at 0.1443 the strongest line such a galaxy has, hydrogen alpha at 7,510 angstrom, would be obvious in a clean part of the red camera, and it is not there; the object is a point source that DESI itself targeted as a quasar; an earlier published spectrum (Krogager and others 2015) gives 1.10; and the SPHEREx spectrum shows hydrogen alpha at my 1.054 at 17 sigma. So I keep 1.054 and mark this one object as not settled. That one argument also started a much bigger check: [how often the two big surveys disagree with each other](../two_surveys/README.md), measured on 353,062 quasars they have both looked at.
- **Without the hint.** I also searched all distances freely, without using Gaia's rough value at all. 178 of the quasars are found this way too.
- **Hydrogen at the right place.** At the new distances the hydrogen line stands out with a typical strength of 10 sigma. At the published distances there is nothing (-0.1 sigma).
- **A list made by somebody else.** Ruturaj Bhosale found wrong distances in the 6dF survey a few days earlier, from other data. I ran 32 of those through my test: all 32 prefer the corrected distance, 26 of them clearly.
- **By eye.** I looked at every one of the 261 spectra.

"Proven" means: the new distance clearly beats the published one, and the hydrogen line is seen at the new place or a modern spectrum confirms it. "Likely" means only the first. I made this split at the end; it can only move names from proven to likely.

## A fresh list checked: AllBRICQS, 28 of 28 right (30 December 2026)
In October 2026 the [AllBRICQS survey](https://arxiv.org/abs/2610.34069) published its last 122 bright quasars and active galaxies of the southern sky. 55 of them have a redshift that this infrared test can reach (0.2 to 4.4). The rules were written down first, and the program searched all distances without using the published one.

- **28 gave a clear answer, and all 28 agree** with the published redshift (typical difference 0.2 percent, largest 1.2 percent). They run from redshift 0.21 to 4.35.
- **27 gave no clear answer.** That says nothing against them.

So I found no mistake in this list. It is also a fair test of the method itself. All values: [allbricqs_check.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/quasar_distances/allbricqs_check.csv).

## Who knew it before

- **Gaia and Quaia** (Storey-Fisher and others 2024) had roughly the right distance for nearly all of them. That is how the suspects were chosen. SIMBAD shows Gaia's automatic value for many, and it is right. New here is the proof with another telescope and another kind of light, and the list of which old values are wrong.
- **Krogager and others 2015** ([arXiv 1410.7783](https://arxiv.org/abs/1410.7783)) already had WEE 34 at 1.10 and saw its strong absorption. They list it under another name, HAQ 1114+1330.
- **Sloan and DESI** have spectra with the right value for 105 of them, NED or SIMBAD have newer values for a few more. They are marked in the table.
- **Ruturaj Bhosale** ([Skydex 3329](https://github.com/macrogrants/skydex/pull/3329), 24 December 2026) was first with the wrong values in the 6dF survey, among them the radio quasars PKS 0150-334 and PKS 2256-388.
- I found no other check of published quasar distances with SPHEREx (arXiv, Zenodo, Skydex, 28 December 2026).
- The NED team got the list on 29 December 2026 (202 entries; one place with two objects was left out).

## The universe is growing, in one picture

![410 quasars](expansion.jpg)

*The healthy quasars from the fair sample, sorted by their published distance. The orange line is always the same colour of hydrogen when it starts its journey. The farther the quasar, the redder it arrives.*

## What this does not say

- 158 suspects stay open, because SPHEREx does not see their lines well enough. For 44 of these, Sloan or DESI already has a spectrum that speaks against the published value. For 200 suspects the published value is the right one and the rough one was wrong. Both groups are in [other_suspects.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/quasar_distances/other_suspects.csv).
- The new values are good to about one percent. For exact work a normal spectrum is still needed.
- "Distance" here means the redshift. The billions of years follow from it with the usual model of the universe (H0 = 70, 30 percent matter).
- The published values are those of Milliquas version 8 in VizieR. A newer private version may have changed some.

- **Later, 29 December:** one of these quasars, OX 036, was listed as the second fastest jet in the sky, because of its wrong distance. The story, with three more jets, is on the page [fast_jets](../fast_jets/README.md).

## Files

- [corrected_quasars.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/quasar_distances/corrected_quasars.csv), [fair_sample.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/quasar_distances/fair_sample.csv), [other_suspects.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/quasar_distances/other_suspects.csv)
- [code](code/): the programs, and [the rules and the log](code/RULES.md)

## Data and thanks

SPHEREx (NASA, Caltech, IPAC). Milliquas v8 (Flesch 2023). Quaia (Storey-Fisher and others 2024), made from Gaia (ESA) and WISE (NASA). NED (NASA, Caltech). Sloan Digital Sky Survey DR20. DESI Data Release 1, through the Legacy Surveys viewer. VizieR (CDS, Strasbourg, and its South African mirror).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
