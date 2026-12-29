# JETS: distances for gamma-ray jets that have none
Rules written 29 Dec 2026, 06:57 ET, before the list is matched. Known at this moment: two cases that came out of MISFITS (below).

**Where the idea comes from.** Two MISFITS without quasar lines (61 = J101948.24+051328.8, 390 = J123444.21-043622.3) are flat radio sources inside the Fermi gamma-ray sources 4FGL J1019.7+0511 and 4FGL J1234.7-0434. Fermi's catalogue of jets (4LAC-DR3, Ajello and others 2022) names exactly these two radio sources and says: type uncertain, no distance. DESI's spectra show the gas of a galaxy at 0.617 and 0.528.
**Why it matters.** About half of the gamma-ray jets of the BL Lac kind have no reliable distance (arXiv 2507.14993). Without a distance nobody knows how strong the jet is, and the test of how much old starlight fills space (it swallows gamma rays) cannot use them.
**Who was first.** Optical campaigns with single telescopes (Goldoni, Paggi, Pena-Herazo, Garcia-Perez, Marchesini and others) and Sloan/LAMOST searches. I found no search of the 4LAC list in DESI (web, Zenodo, Skydex, 29 Dec 2026, 06:57 ET).

**Question.** For which 4LAC-DR3 jets without a redshift does DESI Data Release 1 hold a spectrum, and which of these show a distance?

**Selection.** All rows of J/ApJS/263/24 with no redshift. Match: DESI DR1 primary spectrum within 1.5 arcseconds of the radio or optical position given there.
**Reading.** I look at each spectrum. DESI's own class and redshift are not printed on the sheet. Three answers:
- **firm**: at least two features at one redshift (narrow [O II], [O III], H-beta, H-alpha; Ca H and K, G band, Mg b, Na D; or broad lines).
- **lower limit**: only absorption by Mg II or Fe II (gas in front, or of the home galaxy).
- **none**.
**Control.** The same number of 4LAC jets WITH a listed redshift and a DESI spectrum, mixed in blind. How often do I agree within 0.005 (host galaxy lines) or 0.02 (broad lines)?
**New only if** NED (all redshifts), Sloan DR20, Milliquas, LAMOST/BZCAT and papers found by name do not have it. DESI's own table counts as "DESI had it, nobody told Fermi": reported separately, with credit.
**Limits.** The radio source must be the gamma-ray source; 4LAC gives a probability for that. A galaxy in front can pretend to be the home galaxy: narrow emission AND stars at the same redshift as the point of light make home more likely, but do not prove it.

## Added 29 Dec 2026, 07:06 ET, before any matched spectrum is fetched or looked at
A jet drowns the light of its galaxy, so the lines are weak and the eye alone is easily fooled. A program searches first, the eye decides after it.
- **Program.** Each spectrum is divided by its own smooth curve. For every redshift from 0.02 to 2.5 three patterns are measured: (S) the dips of old stars, from a stack of quiet DESI galaxies; (E) the narrow glow of gas: [O II], [Ne III], H-beta, [O III] twice, H-alpha, [N II], [S II]; (A) narrow absorption by Mg II, Fe II and Mg I. Each has a strength in units of its own scatter over all other redshifts.
- **Candidate** when the best redshift has two of the three patterns at 4 or more, or S alone at 7, or two different E lines at 5, or A alone at 7 (then "lower limit").
- **False alarms.** The same search with false patterns: the star stack mirrored in wavelength, and all line places moved by random 1 to 4 percent. The share of spectra that gives a "candidate" there is printed next to the result. If it is more than 1 in 20, the limits go up before I look at any candidate.
- **Eye.** Every candidate is drawn with the lines marked, mixed with the same number of false-pattern candidates, no names, no DESI value. I say yes or no.
- **Known ones** (4LAC jets with a listed redshift) go through the same chain: how many are found, how many agree within 0.005?
- Broad quasar lines are read by eye separately (DESI's quasar redshift is then usually right, and it is compared).

## Added 29 Dec 2026, 07:10 ET: the search failed its false-alarm test, limits raised, now frozen
Tried on the first 105 matched jets (67 with a listed redshift, 38 without). I saw the results of the 67 known ones and only the NUMBER of candidates among the 38, no redshift, no spectrum.
- First limits: 23 percent of the false patterns gave a "candidate". Star dips almost never fooled it (1 of 210), glow and dips did.
- **Frozen limits (search.py, sha256 f822a1fecf98ccc8...):** S at 7 alone; or S at 4 together with E at 5 or with magnesium; or E at 5 with two of [O II], H-beta, [O III], H-alpha at 5 each, a third line at 3, and the two [O III] lines in a possible ratio; or magnesium: both Mg II dips at 4 and at least two more dips at 3.5 with A at 6. Lines that fit better with a four times wider bell are broad quasar lines and do not count as glow.
- **False alarms now: 6 of 210 (3 percent).**
- Known ones: 23 firm answers, 21 agree with the listed redshift. The two others: J0152.2+2206 (dip of its own gas, 0.004 off) and J0216.5+2313 (listed 0.288, found 0.57). Five "lower limits": all below the listed redshift or equal, as they must be, except J0125.7-0015 (listed 1.077, magnesium dip at 1.76: then the listed value cannot be right; DESI says 2.275).
- 39 of the 67 known ones give no answer. Many of them have broad quasar lines, which this search does not read.
- The 105 stay in the result, but the count of agreement will also be given for the others alone.

## Added 29 Dec 2026, 08:08 ET, after the count, before any candidate without a distance was judged
All 743 matched jets are searched (497 with a listed redshift, 246 without). Counts: with a listed redshift 163 firm, 137 of them within 0.4 percent of the listed one; without: 61 firm, 22 lower limits; false patterns 57 of 1,486 (3.8 percent).
The first set of blind sheets had 299 panels, most of them jets with a known distance. I saw one sheet of it (12 panels) and wrote down nothing. To keep the reading short, a second set was drawn with a new shuffle: all candidates without a listed redshift that are not "sure without the eye", all 57 false ones, and 40 known ones drawn by chance. The reading is frozen in eye2.json before key2.json is opened.
"Sure without the eye": star dips of 11 or more, or gas lines of 12 or more with three lines.

## Added 29 Dec 2026, 08:23 ET: the reading, the literature check, and a second telescope
**Reading (done 08:07, frozen in eye2.json before the key was opened).** All 57 false patterns read "no". Of 27 known ones that I read "yes" and that are firm, 26 agree with the listed redshift. Without a listed redshift: 49 firm "yes" (11 of them sure without the eye), 21 lower limits "yes", 9 firm doubtful, 4 "no".
**Who had it before (08:12 to 08:20).** NED, Sloan, Milliquas and 1CGH asked for each: 19 of the 49 have a published value that agrees with mine, 30 have none. DESI's own table has the right number for 13 of the 30; for 17 it is wrong.
**Found at 08:19: Nlowie and others 2026 (arXiv 2607.26175), spectra of 707 Fermi jets from the SDSS-V telescopes, table fermi_blazar in Sloan's DR20.** They have 208 of my 743. J1310.1-0450 is theirs (0.571), J0237.7+0206 too (0.315). For several others their number and mine contradict each other.
**Test with their light, written before any of their spectra is opened.** The two teams' spectra are independent light. In each SDSS-V spectrum the strength of star dips and gas glow (S and E, same program, same patterns) is read at my redshift and at theirs, best value within 0.0015 in log(1+z). It is compared with 400 places drawn at random from the same spectrum. "Seen" = stronger than 99 percent of the random places. Counted for: jets where both agree (control), jets where mine and the older listed value agree but theirs does not, and jets where only the two of us have a number. The same count is made for false places (my redshift moved by a random 2 to 10 percent).

## Added 29 Dec 2026, 08:38 ET: result of the second telescope
59 jets have a firm distance from DESI light and an SDSS-V spectrum. False places (my distance moved): seen in 0 of 59. Both teams agree (36): seen in 33. The older listed value agrees with mine and theirs does not (10): seen at mine 7, at theirs 1 (that one lies 0.0065 from mine). Only the two of us or no agreement (13): seen at mine 7, at theirs 0. J1209.4+7608 (mine 0.3844) is not seen in the SDSS-V light, which is weak there (3 sigma per point): it goes down to "probable".

## Added 29 Dec 2026, 08:38 ET: TRANSPARENT, written before the test
**Why.** Gamma rays of high energy die on their way when they hit starlight. The farther the source, the lower the energy at which space becomes opaque. A few jets send photons that should hardly have reached us from their listed distance. Such cases have been used as a hint for new particles (axions), into which light could hide on its way. But the whole argument needs the right distance.
**What I saw before writing this.** Of 1,042 jets with a listed distance and a highest photon above 10 GeV, 48 have an optical depth above 1 at the listed distance and 8 above 2 (model Saldana-Lopez and others 2021). One of the 8, J1132.7+0034, is listed at 1.223; the light of both telescopes says 0.68. I also know that SDSS-V gives another number than the list for J0507.9+6737. I have not looked at the others.
**Question.** Are the listed distances of the "impossible" photons wrong more often than those of other jets?
**Test.** Opaque group: all 48 with optical depth above 1. Control group: 96 jets, for each opaque one the two jets nearest in listed distance among those with optical depth below 0.3 and a highest photon above 10 GeV, same class. For every jet in both groups the listed distance is judged in the same way from DESI and SDSS-V light with the frozen search: "right" (seen at the listed place, stronger than 99 percent of random places, or the frozen search finds the same), "wrong" (the frozen search gives a firm answer elsewhere, or a magnesium dip beyond the listed distance), "open" (else). Broad quasar lines count as right when DESI's or Sloan's own quasar redshift with no warning agrees within 0.01.
**Prediction.** More "wrong" in the opaque group. Fisher's exact test, one-sided; below 0.01 counts.
**Second step.** Optical depths again with the best distances. How many stay above 1 and above 2?

## Added 29 Dec 2026, 08:41 ET: the other 498 jets of the Sloan table, written before their light is searched
The Sloan table has 706 jets, 208 of them also in DESI. Their spectra are public, and the test above shows that the table's own distances are often wrong even with the good flag. So the same frozen program reads all 706.
- Same patterns, same limits, two false patterns each. If more than 1 in 20 false ones gives a candidate, the limits go up before any candidate without a listed distance is looked at.
- Known ones: jets with a distance in the Fermi list. How many firm answers agree?
- Blind reading as before: all candidates without a listed distance that are not in the DESI result, all false ones, 25 known ones, mixed, no names, no numbers. Frozen in eye3.json before key3.json is opened.
- A distance that the Sloan team's own table already has within 0.4 percent is theirs.

## 29 Dec 2026, 08:57 ET: TRANSPARENT, result: my prediction failed
Of the 48 opaque jets 20 have light from DESI or SDSS-V: 8 listed distances right, 2 wrong, 10 open. Control: 22 right, 4 wrong, 21 open. Fisher one-sided p = 0.54. No sign that the "impossible" photons come from jets with worse distances. One single case stands: J1132.7+0034 (listed 1.223, light of both telescopes 0.678). The other "wrong" one, J0457.0-2324, is a gas cloud on the way at 0.891 that was already published in 1991, so it says nothing about the listed value.

## 29 Dec 2026, 08:57 ET: BOTH TELESCOPES, written before it is counted
The program always has a best distance, also when it is too weak to count. 208 jets have light from both telescopes. If both weak answers are the same (within 0.002 in log(1+z)), chance is a poor explanation. Rule: count the jets where at least one answer is below the limit and both agree. The chance rate is measured by comparing each DESI answer with the SDSS-V answers of 200 other jets. A pair counts if the best distance is not one that several jets share (a leftover of the instrument), and if the eye sees at least one line in both.
SDSS-V search: 706 spectra, false alarms 43 of 1,412 (3.0 percent). Listed distances: 85 firm answers, 69 agree. Without a listed distance: 61 firm, 26 limits, 83 of these 87 are not in the DESI result.

## 29 Dec 2026, 09:00 ET: blind reading of the SDSS-V sheets frozen
151 panels read without the key: no / unclear / yes and the fingerprint of eye3.json: 1a844d519691b77f4f3bf33d9a77f1bdd93cd284f2c1be634b7303e466b244be 52 18 81

## 29 Dec 2026, 09:48 ET: results of the blind reading, of BOTH TELESCOPES and of the literature check
**Blind reading, SDSS-V (key opened 29 Dec after the freeze).** All 43 false patterns read "no". Of 108 real panels 81 "yes", 18 "unclear", 9 "no".
**BOTH TELESCOPES.** 208 jets have light from both. For 168 at least one answer is too weak to count alone. 46 of these agree within 0.002, chance would give 0.63.
**Literature (NED, Sloan, Milliquas, 1CGH, the table of Nlowie and others 2026).** Left over as found nowhere: from DESI light 28 distances, 1 probable distance and 9 lower limits, from SDSS-V light 1 distance, 1 probable distance and 7 lower limits, and 2 probable lower limits that are weak in each light but at the same place in both. DESI's own table already has the right number for 12 of the 28; there my part is only the check by eye and the fact that nobody had listed it for the Fermi jet.
**The table of Nlowie and others against its own light.** 27 of their 573 distances with the good flag are impossible: gas farther away than the listed place absorbs the jet's light. Their paper says openly that 38.7 percent of the distances miss when compared with 111 known ones.
**Fermi's list (4LAC) against the light.** 11 listed distances look wrong and I found nobody who had said so (7 distances, 4 lower limits, one of the 7 weak). Five more had been noticed by others before me. J1301.5+4413 was dropped: a step of the instrument.
**J1419.3+0444:** listed at 0.143. I saw gas at 1.6821 in both telescopes and thought it was new. It is not: Bergeron and others published it in 2011 (z at least 1.684), and Sloan's early spectra gave 1.79. The wrong 0.143 comes from Sloan's 2016 table and was copied into the lists of the jets.

### The Mg b question and the iron test (29 Dec 2026, 17:00)
The question, raised by the table's first author, who also named the test: could the dark lines of J0438.9-4521 be something else? Mg b of a galaxy at 0.0709 falls on Mg II at 0.98. Test: Fe II and Mg I must be there too. Done on all 27 (jets/mgtest.py, refine.py, mgfig.py, lock.py): J0438.9 has Fe II 2344/2383/2600 at 6/10/7 sigma, no Ca H, K, G band, Na D. 22 of 27 have the Mg II pair and at least one Fe II line above 4 sigma in SDSS-V alone, 16 two or more; five weaker (J0359.4, J1322.3, J1325.6, J1756.3, J2353.8). In 12 of 27 the table redshift puts a galaxy line on a strong line of the far gas, 1.8 +- 1.2 expected (none of 5,000 random trials reached 12): the galaxy template locks onto the absorber. Our first redshifts were up to 0.002 off (coarse grid); refined ones in refined.json.

## 29 Dec 2026, 17:20: the second witness
* DESI test (desitest.py, desitest.json): nine of the 27 have a DESI DR1 spectrum, eight usable. Six show the gas in both telescopes at the same redshift (J0457.0-2324, J1107.6+0222, J1419.3+0444, J1003.4+0205, J1325.6-0227, J0359.4-0236). J1756.3+5522 shows it only in DESI. J1322.3-0606 stays weak in both (Mg II 3 sigma, no iron): DOUBTFUL.
* Rule for "firm": Mg II pair and an Fe II line above 4 sigma in the SDSS-V light, or both Mg II lines at 5 sigma or more in DESI. Result 24 firm, 2 likely (J0359.4-0236, J2353.8-3911), 1 doubtful. I had wanted to call J0359.4-0236 firm; the rule says no (DESI Mg II 4.5 and 5.9 sigma), so it is "likely".
* The values used are those of the SDSS DR20 value-added catalogue. The authors' website shows the same for 27 of 27 (bk.json). Earlier I wrongly called it the arXiv table.
