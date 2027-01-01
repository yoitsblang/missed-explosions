# One quasar, seen twice: the galaxy in front of J1827+7126, and how far away both are

**Place (J2000):** 18:27:21.08 +71:26:02.8 (276.83785, +71.43412), in the constellation Draco.

A quasar is a giant black hole swallowing gas in the middle of a far galaxy. It can outshine a hundred billion stars. Here the light of one quasar passes another galaxy on its way to us. The gravity of that galaxy bends the light, and we see the same quasar twice, on two sides of the galaxy. Such a pair is called a gravitational lens.

This pair of points was already on a list of possible lenses (Dawes and others 2023, their lowest grade, C). Nobody had said yes or no, and I found no distance for the quasar in any catalogue. With two space telescopes whose data became public this year, most of the answer can now be given.

![Pictures and spectrum](J1827_two_lights.jpg)

*Top: Euclid. On the right the two quasar points were taken away by the computer; the dark spots with coloured rims are what is left of them. Bottom: the light of the whole group in SPHEREx, split into the galaxy (yellow) and the quasar (green).*

## What I found

| | |
|---|---|
| Two points | 0.97 arcseconds apart, as sharp as stars, the upper one about 2.4 times brighter |
| Between them | a galaxy, seen in all four Euclid filters, slightly stretched (axis ratio 0.76) |
| Distance of the quasar | **redshift 1.357**: its light travelled about 9.1 billion years |
| Distance of the galaxy | **redshift 0.22 ± 0.03**: its light travelled about 2.7 billion years |
| Weight of the galaxy inside the ring | about 29 billion suns |
| Delay between the two images | about 3 days |

The last two rows follow from the lens model and the galaxy's distance; the first four are measured.

## Why I think it is a lens

- **The galaxy is there, where it has to be.** It lies between the two points. A galaxy sitting on one of the points explains the pictures far worse.
- **Two telescopes agree on it.** Euclid sees the galaxy as a shape: 248 microjansky in the H filter, and 100 for the two points together. SPHEREx cannot see any shapes, it only sees colours. Its spectrum alone splits into a galaxy with 256 and a quasar with 101.
- **An ordinary galaxy is enough.** A simple lens with the shape of the visible galaxy puts both images in the right places and gives the right brightness ratio (chi-square 0.9; with a small pull from outside, 0.4). The stars that we see weigh about as much as the bending needs.

## What is not proven

- **There are no separate spectra of the two points.** SPHEREx sees both together. A telescope on the ground with sharp seeing could show in one night whether both are the same quasar. Until then I call it a *probable* lens.
- A star that happens to stand beside the quasar cannot be fully excluded. The colours of the two points agree within 0.2 to 0.5 magnitudes, depending on how the galaxy is taken away.
- **One thing is odd.** The brightest hydrogen line is very strong for so little quasar light: 700 to 950 angstrom wide in the quasar's own frame. In 38 single quasars I measured 110 to 763, with 422 in the middle. The split of the light may be a little wrong, or small stars in the galaxy dim one image (this happens in many lenses and hits the lines less).

## Can this method be trusted?

I tested it on objects whose answer is known.

- **Quasar distance** (48 single quasars, 30 known lenses): when the best answer was clearly ahead of the next best (a lead of 21 or more), it was right **20 of 20** times. J1827+7126 has a lead of 110. *(Later the same day, with more known lenses: 54 of 54.)*
- **Not a galaxy by mistake:** 26 ordinary galaxies never reached that lead.
- **Galaxy distance, first test: missed.** Of nine known lenses that passed my limit, six were right. I had asked for 70 %. All four with a very clear signal were right, but I saw that only afterwards.
- **Galaxy distance, second test, on 19 fresh lenses, with the stricter limit written down first: passed.** 12 of 13 right above the limit, 18 of 19 in all, typical error 0.02. *(Later the same day, on 70 more lenses: 15 of 18 above the limit. In all 31 of 35. See [lens_distances](../lens_distances/README.md).)* J1827+7126 is far above that limit (3,071; the limit is 1,000).
- **Galaxy in the Euclid pictures:** found in 14 of 16 proven lenses; false alarm in 1 of 62 made-up quasar and star pairs.

The tables: [known lenses](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/quasar_lens_J1827/test_known_lenses.csv), [single quasars](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/quasar_lens_J1827/test_single_quasars.csv), [spectrum of J1827+7126](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/quasar_lens_J1827/spectrum_J1827.csv). The programs are in [code](code).

## Who did what before

- The pair was found and listed as a possible lens by **Dawes and others 2023** ([Astrophysical Journal Supplement 269, 61](https://ui.adsabs.harvard.edu/abs/2023ApJS..269...61D)) in the DESI Legacy Surveys.
- SPHEREx was used for lens candidates before me by **Raymond Flanagan** ([15 December 2026](https://zenodo.org/records/25250440)) and **Erwan Tous** ([27 December 2026](https://zenodo.org/records/25680523)). This object is in neither list.
- New lens candidates from Euclid's pictures: **He, Tang and Shu** ([arXiv 2611.39459](https://arxiv.org/abs/2611.39459)).
- Known lenses for the tests: the CASTLES list and **Lemon and others 2023** ([arXiv 2206.07714](https://arxiv.org/abs/2206.07714)). Known quasars: the Milliquas catalogue. Light templates: Polletta and others, Ilbert and others, as shipped with LePhare.
- Data: ESA Euclid DR1, NASA SPHEREx DR1, ESA Gaia.

Searched without finding it settled: the lens papers I have, Zenodo, Skydex, NED, arXiv, the web (28 December 2026). If somebody was first, please tell me and I will write it here.

---
*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
