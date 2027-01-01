# Nine riddles, five answers

A team of astronomers has been hunting for the last bright quasars that nobody had noticed. A quasar is a giant black hole swallowing gas, so bright that it can be seen across most of the universe. The team is called AllBRICQS. They pointed telescopes at 241 bright dots of light and could say what almost every one of them was. **Nine dots beat them.** In their papers of 2023 and 2025 these nine stand in tables called "unidentified" and "unclassified".

I found answers for five of the nine, in infrared data that did not exist when the first paper was written.

![Five answered riddles](nine_riddles.png)

## Why they were hard, and why it works now
You learn how far away a quasar is from the colors in which its gas glows. The universe stretches light on its way, so the glow of hydrogen arrives at a longer wavelength the farther it has travelled. In these nine the visible part of the light is a mess: clouds of iron and other gas in front of the black hole eat pieces out of it, and the usual landmarks are missing.

Infrared light passes much more easily. NASA's space telescope SPHEREx has been scanning the whole sky in infrared since 2025, and its data are free. The strongest line of hydrogen (H-alpha) falls right into its range.

## The answers

| Object | What the astronomers wrote | What the infrared light says | Light on its way for |
|---|---|---|---|
| **J0304-6020** | no idea | redshift **0.78** (hydrogen at 13.9 sigma) | 6.7 billion years |
| **J1040+6711** | 0.74 or 2.75, "both scenarios, however, remain speculative" | **0.72** (17.9 sigma) | 6.4 billion years |
| **J2309-1512** | "possible z = 0.54" | **0.54** (11.2 sigma): they were right | 5.3 billion years |
| **J2331-0836** | "possible z = 0.66" | **0.65** (7.2 sigma): they were right | 6.0 billion years |
| **J0712+3142** | 0.72 | **2.35** (11.2 sigma): much farther away | 10.7 billion years |

"Sigma" says how far a signal stands above the noise. Five is the usual bar for a discovery. The redshifts are good to about 0.02.

**J0304-6020** is the brightest of the nine, magnitude 15.4. Gaia's own computer had put it at redshift 3.1, another list at 2.6. Before I looked at the infrared light I read the astronomers' printed spectrum and wrote down a forecast: 0.77, so the hydrogen must appear at 1.16 microns. It did.

**J0712+3142** is the surprise. At its true distance it shines with roughly **330 trillion times the power of the Sun**, which puts it among the most powerful quasars known. A second hydrogen line stands at 4.29 microns, where it belongs. The astronomers' own visible spectrum fits as well: there are wide bites just short of the places where carbon and silicon should glow at this distance, the mark of gas that is being blown out toward us. One caution: if a galaxy in front of it magnifies it, its real power is smaller. I see no sign of one in the pictures, and ESA's Gaia satellite sees one single sharp point (its fourth data release, checked on 29 December). Two images closer together than about a fifth of an arcsecond would still escape it.

## The four that stay open
- **J2330+3937**: the search says 1.78 with 4.6 sigma. That fits the astronomers' estimate of 1.9 roughly, but my bar is 6.
- **J1418+6702**: at the astronomers' 1.80 the hydrogen line falls into a gap in the data. No answer.
- **J1728+0916**: nothing above 3.8 sigma. No answer.
- **J0219+4828**: no line, and its infrared light falls off the way starlight does. Probably not a quasar of the usual kind. No answer.

SPHEREx keeps scanning the sky, so the first two could be settled with its next data.

## How I made sure
- The rules were written down before I looked at the infrared result of any of the nine: a program searches all distances without being told anything, and an answer only counts with at least 6 sigma for the whole pattern, 5 sigma for the main hydrogen line, and a clear lead over the second-best distance. They are in [code/RULES.md](code/RULES.md).
- **Six quasars with a known distance went through the same program.** Five came out right (0.822 for 0.813, 0.891 for 0.878, 0.648 for 0.65, 0.665 for 0.665, 0.363 for 0.365). For the sixth the program found nothing strong enough and gave no answer. None came out wrong.
- **None of the five moves.** A star in our own Milky Way would drift across the sky. Gaia's fourth data release puts all five at less than 0.05 thousandths of an arcsecond per year, as it must be for something billions of light-years away.
- My forecasts from the printed spectra were 0.77 for J0304-6020 and 0.64 for J2331-0836. Both held. For J2309-1512 I leaned weakly to 0.74, and that was wrong; the astronomers' 0.54 is right.
- On 29 December 2026 I found no measured distance for any of the nine in NED, the Sloan survey, DESI, LAMOST, the Million Quasars list, the QUBRICS list of 3,501 bright quasars, Skydex or Zenodo. The only values are the astronomers' own estimates above and rough computer guesses from colors (the CatNorth list has 2.6 for J0712+3142). SIMBAD could not be reached that day.

## Who did what
The nine objects were found and first observed by the AllBRICQS team: [Onken and colleagues 2023](https://arxiv.org/abs/2209.09342) and [Choi and colleagues 2025](https://arxiv.org/abs/2508.06028). Using SPHEREx to find the distances of quasars is not my idea either: [Davies and colleagues](https://arxiv.org/abs/2603.10135) did it for 290 of them in March 2026. What is new here is the answer for these five.

Data: SPHEREx (NASA/JPL-Caltech), read exposure by exposure. Photos: Legacy Surveys (DESI, NOIRLab, LBNL) and Pan-STARRS. Table: [nine_riddles.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/nine_riddles/nine_riddles.csv). Programs: [code](code).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
