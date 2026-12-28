# T3: the frozen rule 3 on explosions that stand in the official register without a type. Written 28 December 2026, 09:43 ET, before any of their spectra were loaded

**Sample:** big/at.json, 1,061 of my Gaia candidates (sn/cand.json, chosen by light curve weeks ago) that lie within 2" of a register entry without a type (register of 28 December 2026, 14 UT). None was used in exam 1 or 2. Rule: v3/rule3.py, unchanged. One run.

**Before that, an impostor test** (exam 2 only had real supernovae): every register object of 2014-07-25 to 2020-01-20 with a type that is NOT a supernova (CV, Varstar, Nova, LBV, M dwarf = "stars"; AGN, QSO, TDE, Galaxy = "cores"), with a Gaia DR4 source within 1" and G < 19.5.
- A group is safe if at most 5% of it gets an answer.
- If "cores" is not safe: no type for events within 1.5" of a galaxy core.
- If "stars" is not safe: no type for events without a galaxy within reach or within 15 degrees of the Milky Way's plane.
- In any case no type for redshifts below 0.004.

**Second check afterwards:** galaxies with a measured (spectroscopic) redshift in NED. Needed: at least 90% within 0.02, and better than all of 10,000 shuffles. If this fails, nothing is published except the failure.

**Third check:** types claimed anywhere else (Open Supernova Catalog, papers), looked up only after the run. Needed: at least 90% the same.

---
## Impostor test, run once on 28 December 2026, ~10:52 ET (big/imptest.py, big/imptest.json)
| group | objects | got an answer | share | verdict |
|---|---|---|---|---|
| stars (90 CV, 32 variable, 7 LBV, 7 nova, 7 M dwarf) | 143 | 3 | 2.1% | safe |
| cores (48 AGN, 18 galaxy, 13 torn stars, 8 QSO) | 87 | 5 | 5.7% | NOT safe (limit 5%) |
| other (3 LRN, gap, ILRT) | 5 | 0 | 0% | |

The five in cores were all called "type II" (three torn stars: 2019qiz, 2019azh, 2018hyz; two AGN: 2018hve, 2018fap). None was called Ia or Ib/c.
**So, by the rule above: no type for any event within 1.5" of a galaxy core.** And none for z < 0.004 (this would also have removed the wrong nova 2018bej, z 0.000).
Our own 211: of the reports sent or about to be sent, only 2015lu (S38, type Ia, 1.1" from the core, galaxy distance agrees) lies inside 1.5". It had been sent before this result. All type II of ours are 4" or more from a core, or have no galaxy.

---
## Clarifications, written 28 December 2026, 10:56 ET, before the run on the 1,061 (about half of their spectra are on disk, none has been looked at or judged)
- **Galaxy of an event** = the nearest NED object of type G within 30" of the event. It counts for the second check only if NED gives that same object a redshift with a spectroscopic flag (S...). No swapping to another galaxy afterwards.
- **Close to a core** = a NED galaxy, or the galaxy in my own table (at.json "gal"), within 1.5". Such events keep their answer in the file, marked "core", but no type is published.
- **Third check:** claimed types from the Open Supernova Catalog and from the register itself (a later classification), same three families (Ia, II with IIb counted right for II or Ib/c, Ib/c).
- The shuffles are done among the events that have a spectroscopic galaxy redshift.

---
## Result, 28 December 2026, 11:47 to 11:51 ET (run3.py once; run3.json sha256 25dc4fb2...)
**1,061 entries, 1,057 judged, 311 answers: 192 Ia, 86 II, 33 Ib/c.** By brightness: G < 16.5 23 of 44, 16.5-17.5 107 of 208, 17.5-18.5 153 of 481, fainter 28 of 328.

**Second check (galaxies): PASSED.** Spectroscopic redshift of the nearest NED galaxy: 121 events, 119 within 0.02 (98.3%, needed 90%). Without cores 114 of 116. Median error 0.003. Of 10,000 shuffles none as good (best 98 of 121). The limit of 0.02 is loose for such near galaxies, so also: within 0.005 88 of 116 (shuffled: 23 on average, best 37 of 3,000 tries).
The two misses: 2017edu (0.217, galaxy 0.020; type Ia is right, distance wrong) and 2016iag (0.016; the nearest galaxy, 5.9" away, has 0.374, probably one far behind).

**Third check (types claimed elsewhere): PASSED, but close.** 24 events have one in the Open Supernova Catalog. 22 of 24 agree with every claim there = 91.7% (needed 90%).
- 2016N: II there (also on the Bright Supernovae page of Purdue), Ib/c here: wrong here.
- 2016dpd = ASASSN-15ug: the catalog itself has "II P" twice and "Ia" once; II here. Counted as not agreeing.
- I had also added the Gaia alerts page as a source (not named in the rule). It calls 2016eld Ia, the Open Supernova Catalog calls it Ic, the answer here is Ib/c. With this source: 21 of 24 = 87.5%.
- Type Ib/c is the weak spot: 3 answers can be compared, 2016eld (disputed), 2016N (wrong), 2017gpn (IIb, right).

**Left out by the rules:** 19 within 1.5" of a galaxy core, 5 with z < 0.004 (three of them are known novae: 2018fgu, 2018fee, 2019lxy; so this limit works). Also left out: the two whose galaxy disagrees. **Shown: 285 (177 Ia, 78 II, 30 Ib/c).**

Slip: run3.py stopped with an error while printing, after everything was saved. Cause: its own galaxy-light number has the same name ('gal') as the distance to the galaxy. The answers are not touched by it; check3.py and mkt3.py take the distance from at.json.

**For type reports to the register (fixed 11:51 ET, before any was sent):** only Ia and II, lead (lr) of at least 0.3. In exam 2 all 120 such answers were right; the four wrong ones all had less than 0.29. Not sent: cores, z < 0.004, a measured galaxy distance that disagrees, a colour estimate of the galaxy that is off by more than 0.03, and events that carry a type elsewhere (the credit for the type belongs to those people).

---
## Two more checks, made 28 December 2026, 11:56 to 12:00 ET, after the run and before anything was published or sent
**True brightness (absm.py).** From G, the redshift the program gave and the dust of the Milky Way (SFD from IRSA). This check was not planned beforehand. It should have been.
- Six are brighter than M = -20.0, which normal supernovae are not: 2017chp (-24.5), 2016jng (-23.0), 2017cah (-21.8), 2017fay (-20.9), 2018dew (-20.2), 2017awu (-20.2). Their answers are wrong, or at least their distances are. **Taken out.** 2017chp has "candidate CV" as comment on the Gaia alerts page. Five of the six had a lead under 0.23.
- Three type Ia are fainter than M = -16.5: 2018gfd (-16.3, although its galaxy has the same redshift), 2019cch (-15.5), 2016ggt (-14.2). Kept, marked "doubtful", never sent.

**Comments on the Gaia alerts page (gsacom.json).** 222 of the 285 have an alert.
- 2017fzo: "CV candidate MASTER OTJ011146.67-810821.2", no galaxy to be seen. **Taken out.**
- The Gaia team ran its own quick program on these same coarse spectra at the time (GS-TEC, Blagorodnova and others 2014) and wrote its guess into the comment for 67 of the 285. It must be credited, and "nobody had ever named a type" would be wrong for these. Where both say Ia or II: 60 of 64 agree. The four that do not (2017fpl, 2018ctd, 2017ifq, 2017ihn) all have a lead between 0.36 and 0.43 here.

**Rochester supernova list (roch.py).** It has a type for 24 of the 285. One is 2016jbu, well studied and published (Kilpatrick and others 2018, Brennan and others 2022: an interacting transient): credited, never sent. Of the other 23, 22 agree; 2016N does not.

**New, stricter rule for type reports to the register (12:00 ET, none sent yet):** the old rule, and also: true brightness between -20.0 and -16.5 for Ia, between -20.0 and -14 for II; no disagreement with the Gaia team's guess; lead of at least 0.45, or at least 0.30 together with one independent support (same guess by the Gaia team, or a measured galaxy redshift within 0.01).

**By eye, 12:06 ET, before sending:** of the 142 that pass the stricter rule I hold back 15 with a noisy or odd spectrum: 2015is, 2016bfa, 2016dwq, 2016eby, 2016gif, 2016gka, 2017ebn, 2017gmy, 2017inf, 2018agd, 2018gf, 2017evk, 2019cwl, 2018buu, 2017iri. Leaves 127 type reports.
