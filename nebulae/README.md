# Two probable planetary nebulae that are on no list I could find

**New, 28 December 2026: [a round shell of gas in Carina with a very hot star in its middle](J0915-6033.md). It is the stronger of the two.**

[![The nebula in Carina](N2_gas.png)](J0915-6033.md)

# The first one, in Canis Major

![A faint blue disc with one star in the middle](J0719-3018.png)

**J071905.6-301822** (RA 109.77347, Dec -30.30625, galactic 243.0 -7.9). Found on 27 December 2026.

A round, even, blue-green disc about 13 arcseconds across, with one star in its middle, a brighter ring inside and a very faint outer shell. It looks like a planetary nebula: gas that a dying star has thrown off and still lights up. **Since 28 December 2026 it is settled that it is glowing gas in our own galaxy, see the next section. That it is a planetary nebula, and not another kind of gas cloud, only a spectrum can prove.**

## It is gas: the hydrogen test (28 December 2026)

![The disc in blue-green light, in hydrogen light and in all red light, and how it compares](N1_gas.png)

Hydrogen gas glows in one exact shade of red, called H-alpha. Around the year 2000 the UK Schmidt Telescope in Australia photographed the southern Milky Way on film through a filter that lets only this shade through. In that picture the disc is plain to see. In the ordinary red picture it is almost gone.

I wrote down the rule before measuring: gas if the disc stands out by more than 5 times the scatter, and if it is at least 3 times brighter in H-alpha than starlight of the same red brightness would be.

| | H-alpha compared with starlight |
|---|---|
| 14 galaxies | 0.9 to 1.9, and one 3.2 (it is squeezed between two bright stars whose light spills over) |
| 20 known planetary nebulae | 4.8 to 79 for 19 of them. One failed, 1.6 (a bright star beside it) |
| **this disc** | **15.7** (11 to 25), 14.5 times the scatter |

The filter only lets light through that is hardly shifted (up to about 2,800 km/s), so a distant galaxy cannot do this. Honest detail: I had looked at the picture once before I wrote the rule, and for the small nebulae and bright galaxies I had to measure the whole object with its core, because my star mask covered them. Numbers: [h_alpha_test.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/nebulae/h_alpha_test.csv), rule and program in `code/`.

## The first signs

| Test | Result |
|---|---|
| Blue-green light (DECaPS2, g) | there, 12 times the scatter of 285 empty places around it |
| Red light (r) | there, weaker (7 times) |
| Near infrared (i, z) | nothing certain (1.7 and 1.0 times). A galaxy of the same brightness should show there, see below |
| Old photographic plates (DSS2 blue) | there (7 times) |
| SkyMapper, Australia (g) | there (6.6 times) |
| Pan-STARRS, Hawaii (g) | weak (3.8 times) |

Four different telescopes, so it is not a reflection inside one camera. The survey does contain such reflections; my search found some of them too.

**The star in the middle:** Gaia DR4 5605272452626557440, G 20.56, within half an arcsecond of the centre. No measurable parallax (0.45 +- 0.46 mas) and hardly any motion, so it is far away. It is less blue than a bare hot star should be (g-r about 0.15 to 0.2). Dust in front, or a cooler companion, could do that. It may also be a star that only happens to stand there.

## Could it be a galaxy?

*Written on 27 December, before the hydrogen test above. The answer is no.*

That was the main other possibility, so I tested it (added on 27 December, 19:10 ET). The same search also stopped at two blue spots that turned out to be galaxies: they look alike in the colour picture, but both have clear light in i and z.

For this disc, measured with zero points from Gaia stars and with 0.187 mag of dust reddening (SFD) in front: i/g = 0.31 +- 0.34 and z/g = 0.48 +- 0.50, as flux ratios.

| What it might be | expected i/g and z/g | chance to measure this |
|---|---|---|
| ordinary blue galaxy | 2.1 and 2.5 | less than 1 in 10,000 |
| very blue dwarf galaxy | 1.6 and 1.8 | 3 in 10,000 |
| the most extreme blue galaxy | 1.3 and 1.4 | 6 in 1,000 |
| gas without i and z light | 0 and 0 | 4 in 10, fits |

So gas is the better answer, but an extremely blue galaxy is not fully ruled out. A simpler way to measure, with means instead of medians, gives i/g = 0.69 +- 0.45, which is less clear. An earlier version of this page said flatly that starlight would show in the near infrared. It should have given these numbers.

## Could it be a passing comet?

No. A comet glows green and blue too, and on 27 December 2026 my search did catch one: comet C/2018 A6 (Gibbs), which sat in the DECaPS2 map on 1 February 2019. A comet is gone the next night. This disc stands in the same place on the old blue photographs of the Digitized Sky Survey (7 sigma), in SkyMapper (6.6 sigma), more faintly in Pan-STARRS (3.8 sigma), and on three nights of the Dark Energy Camera (10, 11 and 12 January 2019).

## Where I looked

Not in MASH I and II, the Strasbourg-ESO catalogue, Kerber 2003, Le Du 2022, or the tables of planetarynebulae.net (state of 23 December 2026, 1,322 entries, plus its spectra list; the nearest entry is 2.4 degrees away). No nebula table at VizieR has anything within 10 arcseconds.

Added on 27 December 2026, evening: also not in the central star lists of Chornay & Walton (2020, 2021) and Gonzalez-Santamaria and others (2019, 2021), which start from the HASH database, nor in Weidmann and others (2020). The nearest entry is 2.0 degrees away (PHR J0726-2858).

**HASH, checked on 28 December 2026: neither nebula is in it.** [HASH](http://202.189.117.101:8999/gpne/) (University of Hong Kong) is the main database of planetary nebulae. It also holds the unproven and the rejected ones, and its makers searched the same H-alpha films by eye. I asked its full database for everything within 15 arcminutes of both places: nothing. As a control the same search found Abell 1 at 0.1 arcseconds. The nearest entries are M 4-1, 1.1 degrees from the first nebula, and Wray 17-26, 16 arcminutes from the second. **Still not checked:** SIMBAD. Its servers in Strasbourg are offline after an attack ([notice](https://cds.unistra.fr/)), and the two mirrors did not answer. If you know an earlier mention, it belongs here and the credit goes there.

## How it was found

A program goes through the public colour map of DECaPS2, 5 to 10 degrees off the plane of the Milky Way. It looks at the darkest pixels between the stars, and keeps round glows that have little near-infrared light. On 44 known nebulae of 14 to 90 arcseconds in this region the first filter keeps 25. It misses small ones and faint ones in crowded fields. The search is still running.

One test it passed without help: it picked out a round blue disc at 08 05 34 -41 56 19 that was missing from my first lists. A check of older catalogues showed that it is KLSS 1-10 (PN G257.8-05.4), long known. So it is no find, but it shows that the method sees such objects, and that one list is never enough.

## What would make it certain

A spectrum of the disc. It would show the oxygen and hydrogen lines, and which kind of nebula it is. A deep picture through an O III filter would help too. At 13 arcseconds and this brightness that is work for a large amateur telescope or bigger, in a southern or low northern sky. January to March is the best time.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: DECaPS2 (Saydjari et al. 2023, DECam, NOIRLab) through the CDS sky maps, DSS2, SkyMapper DR4, Pan-STARRS DR1, Gaia DR4. H-alpha: SuperCOSMOS H-alpha Survey (Parker et al. 2005, UK Schmidt Telescope), through CDS. Galaxies: 2MASS Extended Source Catalog.
