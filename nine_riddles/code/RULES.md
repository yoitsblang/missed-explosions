# BRIGHT: the most powerful quasars that nobody has measured
Rules written 29 Dec 2026, 07:17 ET, after counting candidates (numbers below), before any spectrum is looked at.

**Where the idea comes from.** J1110+3428 (MISFITS) is one of the most powerful quasars known and stood in no list. How many more are there over the whole sky?
**What is known.** Quaia (Storey-Fisher and others 2024, from Gaia DR3 and WISE) lists probable quasars with a rough distance. Milliquas v8 (Flesch 2023) lists the measured ones. Of 10,668 Quaia quasars brighter than G 17.5, 3,929 are not within 4 arcseconds of a Milliquas entry; about 356 of them have a rough redshift above 2.
**Who was first.** AllBRICQS (Onken and others 2023, arXiv 2209.09342; northern part 2508.06028) measures the brightest ones, above about G 16.5, with telescopes one by one. QUBRICS (Calderone, Cristiani, Boutsia and others) did the southern sky. I found no use of SPHEREx for this (web, Zenodo, Skydex, 29 Dec 2026, 07:17 ET).

**Question.** Which bright far quasar candidates have no measured redshift anywhere, and what does SPHEREx say?
**Selection.** Quaia, G < 17.5, no Milliquas entry within 4 arcseconds, galactic latitude above 10 degrees (north or south), then ranked by power (G and rough redshift). Those that Sloan DR20, DESI DR1, LAMOST, AllBRICQS, NED or a paper already measured are taken out and counted.
**Proof.** SPHEREx, the same reader and the same test as in MISFITS: the free search over 0.2 < z < 4.4 with one quasar pattern, run blind to the rough redshift. **Firm** = free search at 6 sigma or more AND H-alpha alone at 5 sigma or more at that place AND the second best redshift (more than 0.05 away) at least 2 sigma lower. **Then** it is compared with the rough Gaia value.
**Controls.** (1) As many bright quasars WITH a Milliquas redshift from Sloan DR16Q, same brightness and rough redshift, through the same chain: how often is "firm" right within 0.03? (2) The candidates' spectra with the wavelengths mirrored: how often "firm"?
**Power.** Rest-frame 5100 A light from SPHEREx, standard correction. Lens caution: a galaxy in front can magnify. Gaia's number of images and RUWE are listed.
**Wording.** Gaia and Quaia saw them as probable quasars first. What is new is the measured distance and with it the power.

## Change of 29 December 2026, about 07:31 ET (before any candidate spectrum was judged)

Earlier work that I had not found when I wrote the rules:
- Porru and colleagues 2026 (QUBRICS, arXiv 2603.06907, table J/A+A/708/A363): 3,501 bright quasars read from Gaia's own spectra, 14 < G < 18.25, more than 25 degrees from the Milky Way's plane.
- Davies and colleagues 2026 (arXiv 2603.10135): 290 quasars confirmed with SPHEREx, among them 203 nearer than z = 4.
- Cristiani and colleagues 2023 (arXiv 2304.00362): 1,672 distances from Gaia spectra. Table only partly readable.
- ginandstocks, Skydex 4215: 34 reddened quasars with first distances from SPHEREx.

So the idea "nobody has measured the bright ones" is wrong for most of the sky. What stays: the candidates that are in none of these tables, in no Sloan spectrum, with no redshift in NED and not in the northern AllBRICQS table: 447 of the 700 most powerful. The queue now runs only on those (3 candidates : 1 hidden control). The limits for a firm answer do not change. The full list of Cristiani 2023 and the first AllBRICQS list (2022) must be checked for every object that I name.

## THE FOUR RIDDLES (written 29 December 2026, 07:36 ET, before any infrared spectrum of them was seen; first result read at 07:38)

Onken and colleagues (AllBRICQS, PASA 2023, arXiv 2209.09342, table A.2 and figure A.14) observed 166 bright sources and could not say what four of them are:
J0304-6020 (BP 15.62), J1728+0916 (16.30), J2309-1512 (16.21, "possible z = 0.54"), J2331-0836 (16.47, "possible z = 0.66").
Skydex and Zenodo have nothing about them (searched today). NED has no redshift for J0304-6020. Gaia's software says z = 3.10, Quaia says 2.62 for J0304-6020.

Before looking: the nine exposures that my normal program kept for J0304-6020 were seen as four raw numbers only (0.77, 0.84, 1.08, 1.09 micron); no line can be read from them.

My reading of their printed optical spectra (figure A.14, by eye), as the forecast:
- J0304-6020: bump at 4,960 A = Mg II 2800, iron humps at 3,900-4,600, 7,500-8,200 and 9,300 A: z about 0.77. H-alpha is then expected at 1.16 micron, Paschen-beta 2.27, Paschen-alpha 3.32.
- J2331-0836: bump at 4,600 A = Mg II: z about 0.64. H-alpha at 1.08 micron.
- J2309-1512: bump at 4,860 A = Mg II gives 0.74; their guess is 0.54. No strong preference.
- J1728+0916: no reading.

Program: spxb.py = spx.py with a tolerance for bright sources (an exposure is only dropped when a pixel near the source is off by more than 4 times the noise AND 15 % of the source's peak); one exposure that is more than 5 times the scatter away from its neighbours in wavelength is dropped.
Controls: AllBRICQS quasars with a sure redshift and similar brightness: J2343-4519 (0.813), J2149+1827 (0.878), J2344-1121 (0.65), J2321-1521 (0.665), J2234-6757 (0.365), J2316-1941 (0.99), run with the same program.
A firm answer needs: free search (no redshift given) at least 6 sigma, H-alpha at least 5 sigma there, second-best redshift at least 2 sigma lower, and at least 5 of the 6 controls right with none firm and wrong. A redshift that differs from my optical reading by more than 0.03 is not "confirmed" but is reported as a disagreement.

### Five more (written about 07:37 ET, before any infrared result of the nine was looked at)
The northern part of the same survey (Choi and colleagues 2025, arXiv 2508.06028, section V.2 and table 2) has five more "unclassified" sources: J0219+4828, J0712+3142, J1040+6711 (the authors discuss 0.474, 0.74 or a galaxy at 2.75: "both scenarios remain speculative"), J1418+6702, J2330+3937. Positions, brightness checked against Gaia DR3: all right. No forecast from me, I have not seen their spectra. Same program, same limits, same controls. So: NINE RIDDLES, and the result is a count of how many of the nine get a firm answer, with the failures named.

### Result of the NINE RIDDLES (29 December 2026, read between 07:38 and 07:59 ET)
Controls: 5 of 6 right in the free search (J2343-4519 0.822, J2149+1827 0.891, J2344-1121 0.648, J2321-1521 0.665, J2234-6757 0.363), J2316-1941 no answer (5.5 sigma at a wrong place, below the limit). None firm and wrong. The bar is passed.
| object | free search | H-alpha | second best | verdict |
|---|---|---|---|---|
| J0304-6020 | 0.777, 11.1 sigma | 13.9 | 9.0 | FIRM, my forecast 0.77 right |
| J2331-0836 | 0.648, 6.1 | 7.2 | 3.7 | FIRM, my forecast 0.64 right, theirs "possible 0.66" |
| J2309-1512 | 0.541, 10.4 | 11.2 | 5.8 | FIRM, their "possible 0.54" right, my weak 0.74 wrong |
| J1040+6711 | 0.716, 16.1 | 17.9 | 9.4 | FIRM, their 0.74 about right, Quaia's 0.474 wrong |
| J0712+3142 | 2.345, 7.8 | 11.2 | 5.4 | FIRM, their 0.72 wrong |
| J2330+3937 | 1.780, 4.6 | 6.8 | 3.2 | open (theirs 1.9) |
| J1418+6702 | 3.722, 3.8 | - | 3.5 | open: H-alpha would fall into a gap of the data at their 1.80 |
| J1728+0916 | 0.203, 3.8 | 3.3 | 2.9 | open |
| J0219+4828 | 0.588, 2.4 | 1.9 | 2.2 | open; its infrared light falls like starlight, no quasar glow |
The mirrored-spectrum number is no useful check for a source with one very strong line (J0712: 7.8): a mirrored line is still a line. Reported, not used.
After the result I looked at the printed visible spectra of the five northern ones (their figure 8): J0712+3142 has wide dips just short of 5,183 and 4,684 A, where C IV and Si IV lie at 2.345; J1040+6711 has a deep dip at 4,820 A = Mg II at 0.72. This is support seen afterwards, not a forecast.

## Added 29 Dec 2026, 08:48 ET: Gaia DR4
Asked for J1354+3148, J1110+3428, J2243-1045, J0712+3142, J0304-6020, J1040+6711, J2309-1512, J2331-0836: one source each at the place (J2331-0836 has a star 4.9 arcsec away), no proper motion above 0.05 mas/yr, RUWE 0.97 to 1.05, double peaks in 0 or 1 percent of the scans.
