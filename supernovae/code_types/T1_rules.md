# T1: type and distance of a supernova from Gaia's own coarse spectra. Rule frozen 28 December 2026, 08:31 ET

**Written before any exam object was looked at. Programs: cl2.py, frozen.py (copies with check sums below). Nothing in them changes after this line.**

- Idea and first use on Gaia spectra: GS-TEC, Blagorodnova and others 2014 (arXiv 1404.7150), and the Gaia Science Alerts team. Ours is a simple comparison program, not theirs.
- Known supernovae: type and distance from the public register (TNS). 118 were on disk while the program was built (dev.txt; 69 usable). All others in controls.json are the exam.
- A spectrum is fitted as a known supernova + ordinary galaxy light, both at the same distance. All spectra of one event must share one distance.
- No outside date, distance or type is used for the judged event. The brightest visit sets the date.
- An answer counts only if: margin >= 0.05 over the second type, gain >= 0.05 over galaxy light alone, supernova share >= 0.3, signal/noise >= 5 in the best spectrum, at least 2 usable spectra, light not steady.
- Three answers: Ia, II (all with hydrogen, IIn included), Ibc (IIb, Ib, Ic).

**Exam (one time):** every known supernova not in dev.txt with two or more Gaia spectra, a type and a distance below 0.2.
- Types pass if at least 90% of the counted answers are right.
- Distances pass if at least 90% of the right-typed ones are within 0.02 of the register's.
- Each type is also reported alone. A type with under 80% right is not used for our own finds.
- Known weak point before the exam: the 69 are bright and near (below 0.03). Far ones test whether the shift works.

**Then, and only if passed:** all 211 of our Gaia supernovae, one time. Results published with pass and fail counts. The galaxy's own distance, where somebody measured it, is a second check that the program never sees.

**Honest history:** version 1 got 68 of 70 right for a wrong reason. Two "known supernovae" were really spectra of their galaxies, so anything with galaxy light was called Ia. Version 2 has a galaxy part and 35 plain galaxies as a trap (23 usable, 0 passed).
3b5d642a03f4972d693a7d4422cc5c8e4c69231faf5b806e6e7e5d7fd129d095 *cl.py
8929a3cb8f166bb3fe64bc7d0bbf2a0d9b95a0deb495627fec6e23ac0ecc0c1d *cl2.py
ee0dc650b99dbf5342944fdac71ad1f70ee3340c7345df7759172598ecde10d8 *frozen.py
d89d13239afd38ff1cb2c70b25f6595bfceaa02ecb0201a1e7f26c0853c84b7c *sp.py
72eabff54339d4f99243c8a8718c137c985426e891ea6da883aa4a68535681f2 *dev.txt
aa112483a3d75b551af171f2370036819e48a0169be61dd25d0901ed6f977d87 *controls.json
29a68c200482b812d6f6ee3f140e3388627851fd71904f8e9a91cdb3d64ddbd4 *galaxies.json
abaff417b3d32056e127ef113811bd7fece51a26075064f25b587af75649d029 *flat.npy

## Exam result, 28 December 2026, 08:56 ET

**FAILED for types, passed for distances.** 141 known supernovae, 112 usable, 68 answers. Type right 59 of 68 = 87% (limit 90%). Distances: 59 of 59 within 0.02, median error 0.003.
By answer: Ia 16 of 22 right (73%), II 31 of 33 (94%), Ibc 12 of 13 (92%). Bright ones (G < 17.5) 38 of 40, faint ones 21 of 28. So version 2 is not used on our own finds. exam.json keeps every answer.
