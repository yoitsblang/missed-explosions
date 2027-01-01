# How far away are the galaxies that bend the light?

Sometimes a galaxy stands exactly in front of a much farther quasar. Its gravity bends the quasar's light, and we see the same quasar two or four times. Astronomers use such lenses to weigh galaxies with their dark matter, and to measure how fast the universe expands. Both only work if you know **how far away the galaxy in front is**. For many proven lenses nobody has measured it, because the galaxy is faint and drowns in the light of the quasar.

NASA's space telescope SPHEREx sees each lens as one blurred dot, but in 102 colours of infrared light. I split that light into a quasar and an ordinary galaxy and let the galaxy's distance run free.

**Result: distances for the galaxies in front of 36 proven lenses. For 26 of them I found no published value.** About one in eight of my values will be wrong (see the tests below).

![J0602-4335](J0602_clock.jpg)

*The lens J0602-4335. Top: Euclid. Bottom: the light of the whole group in SPHEREx, split into the galaxy (yellow) and the quasar (green). A small gap in one of Euclid's three colours was filled in from the other two for the left picture.*

## Six lenses that work as clocks

If a quasar flickers, one image shows it days or months before the other, because its light took a shorter road. That delay, together with the galaxy's distance and weight, gives the expansion speed of the universe. For all six lenses below others have measured the delay. For five of them I found no published galaxy distance.

| Lens | Delay, measured by others | Quasar | Galaxy in front, this work | Colours of the galaxy alone say |
|---|---|---|---|---|
| J0259-2338 | 211.1 ± 4.8 days (Gaia) | 1.19 | **0.43** (0.42 to 0.44) | 0.40 to 0.51 |
| J1344+6200 | 316.8 ± 7.6 days (Gaia) | 2.21 | **0.59** (0.58 to 0.61) | 0.52 to 0.69 |
| J0501-4118 | 120.4 ± 2.7 days (Gaia) | 2.10 | **0.37** (0.35 to 0.42) | 0.33 to 0.43 |
| J2124+1632 | 171.8 ± 5.5 days (Gaia) | 1.28 | **0.33** (0.31 to 0.34) | 0.33 to 0.48 |
| J0602-4335 | 23.6 ± 2.1 days (Dux and others) | 2.92 | **0.24** (0.20 to 0.26) | not tried |
| J2305+3714 | 48.8 ± 3.3 days (Gaia) | 1.78 | 0.41 (0.39 to 0.44) | published since: 0.473 |

The last column but one comes only from SPHEREx. The last column uses pictures from other telescopes and no SPHEREx data, so it is an independent check. It agrees for all four that I could check.

**What the clocks say about the expansion.** The usual answers are 67 and 73 (kilometres per second for every megaparsec). With the simplest possible galaxy and nothing adjusted, the four Gaia clocks give 67 (J0259-2338), 70 (J2124+1632), 101 (J0501-4118) and 124 (J1344+6200). If I also allow a sideways pull by neighbouring galaxies, the same four give 60, 51, 70 and 114. J0602-4335, with the lens model of Brady and others, gives about 52, with an error of 10 or more. So these numbers are **not** a new measurement of the expansion. They show that the distances are sensible, and that the result now hangs on the shape and the neighbours of each galaxy. Before I calculated, I had written that sensible distances should give 45 to 110. J1344+6200 falls outside. Its images are very far apart (4.4 arcseconds), so a whole group of galaxies may be pulling, but I found no group in the catalogues.

## An independent check: the neighbours

Heavy galaxies like company. If my distances are right, some of these galaxies should sit beside known galaxy clusters **at the same distance**. Those clusters were found by others in ordinary pictures, without SPHEREx.

- Around **7 of my 42 galaxies** (the 40 in the table and two whose quasar distance is unclear) a cluster is known within 1.5 arcminutes at the same redshift (within 0.04 × (1 + z)): J2350+3654, J0028+0631, J0259-2338, J1458-0202 (0.53, the cluster has 0.525 from spectra), J0245-0556 (0.32 and 0.321), J2124+1632 and J0223-3312 (only its galaxy; the distance of its quasar was unclear, so it is not in the tables).
- I repeated the search with the same distances at 252 empty places nearby. It hit **4 times**. So chance alone gives 0.7 hits in 42, not 7.

I had the idea for this check after the distances were finished, and I chose the limits after a first look. With 0.03 or 0.05 the answer is the same (7 against 4 or 5).

## Weighing them: about two thirds is dark matter

Once both distances are known, the gap between the images gives the weight inside the ring, with everything that is in there. The infrared light of the same galaxy counts its stars. What is missing must be something dark.

![Weight against light](weights_and_light.png)

- **Left: the new galaxies obey the old law.** Bright galaxies pull harder, along one narrow line (light grows about with the fourth power of the pull, known since Faber and Jackson 1976). I drew the line through 35 lenses whose distance others had measured. The 25 galaxies with a new distance fall on it, with the same scatter (11 % against 12 %). When I shuffled the 25 new distances among them, the scatter was as small **once in 2,000 tries**. So as a group these distances are right. The rule for this test was written down before any galaxy was weighed.
- **Right: how much is dark.** In the middle, **62 to 69 %** of the weight inside the ring is not stars. The first number is for heavy star mixtures (Salpeter), the second for light ones (Kroupa).
- **Bigger rings, darker galaxies.** From the smallest to the biggest third of the rings the dark share grows from 65 to 77 % (57 to 71 % with heavy stars), in the old lenses and in the new ones. Out of 4,000 made-up sets of galaxies with the same dark share everywhere, none showed this so strongly. Big rings belong to heavier galaxies *and* look farther out, and this test cannot tell which of the two counts.
- **A mistake I caught.** At first I compared the ring with the size of each galaxy and got an equally strong trend. That one was worthless: brightness errors alone create it, because the brightness enters on both axes (made-up galaxies showed it in 93 of 100 cases). The picture uses the plain radius of the ring, which has no brightness in it.
- That lens galaxies are mostly dark, and more so farther out, was found before with other lenses and other light (Rusin and Kochanek 2005, Auger and others 2010, [Oguri, Rusu and Falco 2014](https://arxiv.org/abs/1309.5408)). New here are the 25 galaxies. If heavy galaxies make more dim small stars than light ones do, part of the trend is stars after all.

All weights: [weights.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/lens_distances/weights.csv).

## Can this method be trusted?

The program was frozen first, and the limit for "clear signal" (1,000) was written down before each test. "Right" means within 0.05 × (1 + redshift).

| Test, on lenses whose answer is known | Right |
|---|---|
| First test, 9 lenses, weaker limit (200) | 6 of 9. **Missed:** I had asked for 70 %. All 4 with a signal above 1,000 were right, which I saw only afterwards |
| Second test, 19 fresh lenses, limit 1,000 | 12 of 13 |
| Third test, 70 fresh lenses, limit 1,000 | 15 of 18 |
| **All with a signal above 1,000** | **31 of 35 (89 %)** |
| Among the new values: lenses with a published value that is not a guess from colours | 5 of 6 |
| Distance of the quasar, all tests | **54 of 54** |

- **Below the limit the method is bad.** With a signal of 300 to 1,000 only 7 of 16 were right. I first called such values "probable" and then took all of them back.
- Wrong in the third test: J1251+2935 (put at the quasar's own distance), B1608+656 (0.76 instead of 0.63) and J0951+2635 (0.14 instead of 0.26).
- **Three of my new values clash with a number in the literature:** J0102+2445 (I get 0.20, published 0.27), J0152-2448 (0.38, a guess from colours says 0.22) and J0123-0455 (0.36, a compiled list says 0.674; the colours in the SDSS survey say 0.36 ± 0.07). A real spectrum has to decide.
- For J0028+0631 the colours of the galaxy say 0.29 and SPHEREx says 0.49. There are two galaxy clusters near it, one at each distance.
- J1025-2246 (0.89) is less sure than its signal suggests. I have no good test above 0.6.
- I corrected nothing for dust in our own Milky Way. I tested such a correction: it moves values by 0.04 at most and does not make known lenses better.
- Lenses whose galaxy came out at the quasar's own distance were left out, because that can also be the quasar's home galaxy.

## Also in the tables

- **20 distances of quasars** in pairs that others had listed as possible lenses, from the hydrogen line H-alpha and others. I found no published spectrum of them. The nicest is J1431+6830 at redshift 3.447: its light travelled almost 12 billion years, and five lines are visible.
- **Two pairs that others had seen as a quasar beside a star**, J0511-5334 and J0542-4911 (Lemon's team). The program did not know this and put the second light at distance zero, which is where stars are.
- **Two published quasar distances that look like typing slips.** J0339-6121 is printed with 2.89, but the lines in the authors' own spectrum fit 1.90, and SPHEREx says 1.91. J0544-5922 is printed with 1.319, the published lines and SPHEREx fit 1.391. Everybody makes such slips, and the papers are excellent.

## Tables

[Galaxy distances](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/lens_distances/galaxy_distances.csv) · [Quasar distances of open pairs](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/lens_distances/quasar_distances_candidates.csv) · [Weights and dark matter](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/lens_distances/weights.csv) · [Third test, all 70 lenses](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/lens_distances/test_70_lenses.csv) · [First two tests](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/quasar_lens_J1827/test_known_lenses.csv) · [Programs](code)

A redshift says how much the light was stretched on its way. 0.24 means that the light travelled about 2.8 billion years, 0.5 about 5 billion, 1 nearly 8 billion, 3 about 11.4 billion.

## Who did what before

- **The lenses were found and proven by others**: mostly Cameron Lemon and colleagues ([2018](https://arxiv.org/abs/1803.07601), [2019](https://arxiv.org/abs/1810.04480), [2020](https://arxiv.org/abs/1912.09133), [2023](https://arxiv.org/abs/2206.07714)), J0602-4335 by Dawes and others ([2023](https://ui.adsabs.harvard.edu/abs/2023ApJS..269...61D)), others by the people named in the GraL list.
- **The delays**: the Gaia Collaboration ([December 2026](https://arxiv.org/abs/2612.02659)) and Dux and others ([2025](https://arxiv.org/abs/2504.02932)). The model of J0602-4335: Brady and others, TDCOSMO XXVI ([2026](https://arxiv.org/abs/2604.24908)).
- **The list of all known lenses** that I used to see what is already published: Ducourant and others, GraL X ([2026](https://arxiv.org/abs/2603.12810)). Also NED, the papers above and web searches.
- The simple law for the delay: Witt, Mao and Keeton ([2000](https://arxiv.org/abs/astro-ph/0004069)).
- SPHEREx was used for lens candidates before me by Raymond Flanagan ([15 December 2026](https://zenodo.org/records/25250440)) and Erwan Tous ([27 December 2026](https://zenodo.org/records/25680523)).
- Galaxy clusters: Wen and Han (2015, 2024), Zou and others (2021). Light templates: Polletta and others, Ilbert and others, as shipped with LePhare.
- Data: NASA SPHEREx DR1, ESA Euclid DR1, ESA Gaia, DESI Legacy Surveys, Pan-STARRS, Dark Energy Survey.

If one of the 26 distances was published before, please tell me and I will write it here.

---
*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
