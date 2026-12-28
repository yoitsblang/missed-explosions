# T2: version 3 of the type and distance finder. Frozen 28 December 2026, 08:58 ET

Version 2 failed its exam for types (87%, limit 90%), see T1_rules.md. Changes, all made without any object of the new exam:
- The bank now holds all 181 earlier known supernovae (178 usable), types from the official register's own type field. Before, my table had some older labels.
- New limit: margin / (1 - fit) >= 0.2, so a noisy spectrum needs a clearer win. All old limits stay.
- IIb shows hydrogen early and loses it later, so II or Ibc both count as right for it. Ia-CSM is left out.

**Exam 2 (one time):** controls2.json, 296 known supernovae never used before, G 16.3 and fainter: all II and Ibc left over, and 120 Ia drawn at random (seed 29).
- Passed if at least 90% of the answers have the right type **and** at least 90% of all answers are within 0.02 of the official redshift.
- For our own finds an answer class is used only if its share of right answers, worked out for a natural mix (Ia 70%, II 22%, Ibc 8%), is at least 90%.
- The result by brightness is published too. For G fainter than 17.5 the answers are used only if that group alone has at least 85% right with 20 or more answers.

**Then, only if passed:** our 211 Gaia supernovae, one time. Where the galaxy has a measured distance, that is a second check.
d16094d049cb58c8ec81aa87a047fc01774e7a283e4a837bbef0ddc098c1969b *v3/rule3.py
3b5d642a03f4972d693a7d4422cc5c8e4c69231faf5b806e6e7e5d7fd129d095 *cl.py
8929a3cb8f166bb3fe64bc7d0bbf2a0d9b95a0deb495627fec6e23ac0ecc0c1d *cl2.py
ee0dc650b99dbf5342944fdac71ad1f70ee3340c7345df7759172598ecde10d8 *frozen.py
d89d13239afd38ff1cb2c70b25f6595bfceaa02ecb0201a1e7f26c0853c84b7c *sp.py
aa112483a3d75b551af171f2370036819e48a0169be61dd25d0901ed6f977d87 *controls.json
99cdad54b5162057d9f9794e34714a472d4ca3c1ab1990e30ca5f336f4f356fa *controls2.json
6ab3920d04db355b4bcc2953bb9db1248a98f68fc14a6e85ac2935097efbb18b *typed_z.json
29a68c200482b812d6f6ee3f140e3388627851fd71904f8e9a91cdb3d64ddbd4 *galaxies.json
abaff417b3d32056e127ef113811bd7fece51a26075064f25b587af75649d029 *flat.npy

## Result of exam 2 (28 December 2026, 09:35 ET, run once): PASSED
- 296 fetched, 293 usable, 153 answers (the rest: "no answer").
- Type right 149 of 153 = 97.4% (limit 90%). Distance within 0.02: 153 of 153 (limit 90%), median error 0.003.
- Natural mix: Ia 98%, II 100%, Ibc 92% (only 6 Ibc answers, 5 right): all three classes may be used, Ibc with a warning.
- Fainter than G 17.5: 65 answers, 63 right (97%): may be used.
- Wrong: SN2016bam (II -> Ibc), Gaia18dcg (Ib -> Ia), Gaia19brh (Ic -> Ia), Gaia18bnt (Ib -> Ia).
