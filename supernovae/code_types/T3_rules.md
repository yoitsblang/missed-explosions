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
