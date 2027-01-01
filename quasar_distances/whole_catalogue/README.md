# The whole quasar catalogue against two big surveys

Milliquas version 8 is the largest hand-kept list of quasars, with 1,021,800 entries. I compared all of it with the spectra that the Sloan survey (SDSS, up to Data Release 20) and DESI (Data Release 1) have published, many of them after the catalogue was closed in June 2023.

**651 quasars have a clearly wrong distance, and two separate measurements agree on a better one. 544 of them were not in [my first table](../README.md).** That is a small number: 895,761 of the 954,859 measured distances could be compared, and the catalogue is right for nearly all of them.

**21,561 of the catalogue's 66,026 unproven candidates now have a spectrum that shows a quasar.** So the list of candidates can shrink by a third.

![Old against corrected](wrong_lines.png)

*Each dot is one quasar. If the catalogue were right, it would sit on the grey line. Most dots sit on a few other straight lines instead, and each of those is one color of gas mistaken for another: 438 of the 651 are within 2 percent of such a mix-up. By chance it would be about 170.*

## The files

| File | What is in it | Rows |
|---|---|---|
| [milliquas_update_complete.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/quasar_distances/whole_catalogue/milliquas_update_complete.csv) | **The short form to use:** all settled corrections from this check and the first one in a single table | 784 |
| [corrections.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/quasar_distances/whole_catalogue/corrections.csv) | Settled corrections: old and new redshift, every reading, and what the new one rests on. The column `in_first_table` marks the 107 already listed before | 651 |
| [all_discrepancies.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/quasar_distances/whole_catalogue/all_discrepancies.csv) | Every entry with a measured redshift where SDSS or DESI differs by more than 0.01, with a status | 12,886 |
| [candidates_with_spectra.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/quasar_distances/whole_catalogue/candidates_with_spectra.csv) | Entries without a measured redshift that now have a spectrum | 22,694 |

Differences are given as the change in redshift divided by (1 + redshift).

## How the entries were chosen, and what is left out

Every entry was compared, whatever its source. Nothing was picked beforehand. An entry is missing from these tables if neither survey has a spectrum within 1.5 arcseconds, if the survey itself marks its value as doubtful, or if the only reading is a "galaxy" above redshift 1.5 (DESI gives that to spectra without features). Stars from SDSS and DESI are only included where the survey had aimed at a possible quasar.

A correction has to pass all of this:
1. The difference is larger than 0.03.
2. Two separate measurements agree with each other and not with the catalogue: two surveys, or DESI or SDSS-V together with the rough value from Gaia's own light (Quaia).
3. Where a spectrum can be downloaded, the new value fits it by eye.

SDSS together with Gaia does not count as two. Quaia was trained on SDSS values, so it can repeat an SDSS mistake. It did so in three of the cases I looked at.

## What the 12,886 differences are

| Status | Entries |
|---|---|
| One of the surveys agrees with the catalogue | 5,321 |
| Small shift, 0.01 to 0.03, mostly broad or absorbed lines | 3,954 |
| Open: one survey says something else and nothing decides it | 2,797 |
| Correction | 651 |
| Gaia's rough value supports the catalogue | 158 |
| The catalogue is probably right, by eye or by Gaia | 5 |

Open means open. It does not mean that the catalogue is wrong there.

## When the catalogue replaced a survey value, was that right?

Mostly yes. For 2,277 quasars the catalogue uses the second redshift in the SDSS quasar list (from the program QuasarNET) instead of the main one. In 601 cases where the two are far apart, another survey has looked at the same quasar. **It supports the catalogue 455 times and the main SDSS value 46 times.** In the other 100 it supports neither or both.

Another 629 entries from DESI's early release now differ from DESI's own newer release. Almost none of them has a second survey to decide, so they stay open.

## The 66,026 candidates

These are objects that the catalogue calls quasars with 99 percent probability, from their color and from radio or X-rays. 22,373 of them now have a spectrum:

| The spectrum says | Candidates |
|---|---|
| Quasar | 21,561 (96.4 percent) |
| Galaxy | 712 (3.2 percent) |
| Star | 35 (0.2 percent) |
| The two surveys disagree | 65 |

A quiet galaxy label does not rule out an active black hole, and the star label is not safe either: of 35 such spectra from SDSS-V, about half show quasar lines or no lines at all. So 96.4 percent is a lower limit. The surveys did not choose their targets at random, so it may not hold for the rest.

The estimated redshifts of candidates are rough, as the catalogue says. About 3 in 10 are off by more than 0.1.

## How it was checked

- **The rules were written down first**, and later changes are logged with their reason.
- **Blind look at the spectra.** I looked at 470 panels showing two possible redshifts in random colors, without knowing which was which. 24 of them were traps with a made-up value. All 24 were caught. Of the large errors with two separate measurements, one turned out wrong (the first one under "Mistakes"), and a few stayed unclear. All of these are left out of the corrections.
- **401 of the 651 were seen that way.** The other 250 rest on the numbers only, nearly all because DESI's spectra could not be downloaded at the time. The column `spectrum_looked_at` says which.
- **Chance neighbors.** With all positions shifted by 30 arcseconds, at most 44 matches remain per quasar list, out of 100,000 to 740,000 real ones.
- **The first table held up.** SPHEREx alone had decided four quasars that now have a new SDSS spectrum. All four spectra show the SPHEREx value or one within 1.5 percent of it. For Q 0136-4135 the survey's program says "star", but its spectrum shows a quasar at 1.231, as SPHEREx did.

## Mistakes I made on the way

- Two surveys can share a mistake. For SDSS J142204.71+353047.7 both programs say 0.06, and the spectrum is a quasar near 1.48 with strong absorption. The catalogue was right.
- Three spectra first looked like stars or a galaxy. They were the wrong files: long ID numbers had been rounded. With the right files all three show the new value.

## Data

Milliquas v8 (Flesch 2023). SDSS Data Releases 16 to 20, including the DR16 quasar catalogue (Lyke and others 2020). DESI Data Release 1. Quaia (Storey-Fisher and others 2024), made from Gaia and WISE. I found no earlier check of the whole catalogue against DESI DR1 and SDSS DR20 (1 January 2027).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
