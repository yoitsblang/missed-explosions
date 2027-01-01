# A lonely, round ball of dust

**15 42 16.1 -43 02 00** (J2000), southern sky, constellation Lupus. A faint blue-green disc, almost perfectly round, about one arcminute wide, with sharp edges and stars shining through it. **I first took it for an unknown dwarf galaxy. It is not. It is a small cloud of dust in our own Milky Way, floating alone.** I found it on no list I could read.

![The ball of dust](dust_ball.jpg)

*DECaPS DR2, Dark Energy Camera, Chile. The picture is 3 arcminutes wide. The green dashes are faults of the camera.*

## How I know it is dust

![Compared with a real galaxy](compare.png)

The lower row is a real galaxy (number 5 below) that is just as bright in red light.

1. **No stars of its own.** In the near infrared, where every galaxy shines, the disc is about five times fainter than galaxy 5, and at least almost twice (2 sigma). In fact nothing is seen there.
2. **It glows in heat light.** At 12 micron it stands out 5.6 times over the scatter, at 22 micron 6.4 times, in the same place and the same size. That is the glow of dust. Compared with its light at 3.4 micron, the 12 micron glow is stronger than in all 71 known galaxies I measured the same way.
3. **The stars behind it are redder.** The colours of 24 stars seen through the disc fit best with extra dust of E(B-V) = 0.14. Random places scatter by 0.05. A chance of about 1 in 75 for a random place, so this alone would not be enough.
4. **Its colour** (g-r 0.57, r-i 0.13 before any correction) is that of dust clouds lit by starlight, not of galaxies ([Román and others 2020](https://doi.org/10.1051/0004-6361/201936111)).
5. **No glowing hydrogen** on the British H-alpha plates (SHS), so it is not a planetary nebula or another gas nebula.
6. **It is real.** The old plates of the UK Schmidt telescope show it too, blue and red.

So the disc does not shine by itself. It is lit by the stars of the Milky Way, like a cloud over a city at night.

## A sniff for soot: a strong hint, not a proof

Dust in the Milky Way carries tiny flakes of soot (chemists call them PAHs). Starlight makes them glow at one exact infrared colour, 3.29 micron. A cloud in our own galaxy shows that glow at 3.29. In a far galaxy it would be moved to longer waves. NASA's SPHEREx satellite photographs the whole sky in about 100 infrared colours, so I looked there on 28 December 2026.

![Extra light at the colour of soot](soot.png)

*Light above the even glow beside it. The lines show how much empty places nearby scatter. Table: [soot.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/dust_ball/soot.csv).*

The ball has extra light at exactly that colour, 3.5 times the scatter. Another dust cloud from my list looks the same (3.4 times), a galaxy shows nothing (0.6 times). None of the empty places is as bright as the ball. **But before I looked I had set the limit at 4 times, so by my own rule this is no answer yet.** The satellite keeps coming back to the same place, and more pictures will decide it.

## How big?

Nobody knows how far away it is. The large Lupus dust clouds in that part of the sky are about 500 light-years away. **If** it belongs to them:

| Distance | Width | Weight |
|---|---|---|
| 500 light-years | 0.14 light-years (9,000 times Earth to Sun) | about 12 Jupiters |
| 1,500 | 0.4 | about 110 Jupiters |
| 3,000 | 0.8 | about 430 Jupiters, almost half a Sun |

The weight comes from the reddening and is good to a factor of two at best. A cloud that light cannot hold itself together, so it should drift apart. Why it is so round and so alone, I do not know.

Radio astronomers know something like it: Andreas Heithausen found tiny gas clouds under one arcminute wide, about as heavy as Jupiter if they are near ([2002](https://arxiv.org/abs/astro-ph/0208531), [2006](https://arxiv.org/abs/astro-ph/0602206)). They suggested that such clouds are common and overlooked. This may be one of them, seen in visible light. That is a guess until a radio telescope looks.

## What would prove me wrong

Written down on 28 December 2026:

- **Right,** if a radio telescope finds carbon monoxide or cold hydrogen there moving at less than 50 km/s, like the Milky Way around us, or if a spectrum of the glow shows ordinary starlight without a shift.
- **Wrong,** if a spectrum shows lines shifted by more than 300 km/s. Then it is a galaxy after all.

## What else the search found

I looked at 511 faint glows with the colour of starlight, 5 to 10 degrees from the band of the Milky Way. 223 are also on the old plates. Every one got the test "stars or dust". It recognised 71 of 84 known galaxies.

- [dust_glows.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/dust_ball/dust_glows.csv): **12 glows are dust**, this one among them. Most are pieces of longer wisps. Four others are small and stand alone (102, 94, 197, 103), but none is as round.
- [unlisted_galaxies.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/dust_ball/unlisted_galaxies.csv): **9 galaxies that are in no galaxy list I could read**, and 8 more undecided ones. The NASA database has only nameless infrared points at these places. They are ordinary galaxies hidden behind the stars of the Milky Way.
- Two glows were known gas nebulae, PHR J0745-3535 and LoTr 8. The search finds the right things.

## What is weak

- "On no list" means: not in NED, not in the lists of dark clouds (Barnard, Hartley 1986, Dutra 2002, Dobashi 2005 and 2011), bright and reflection nebulae (Cederblad, Lynds, Magakian 2003), cold clumps (Planck), gas clouds (Miville-Deschênes 2017), nor among the IRAS and AKARI heat sources. SIMBAD and HyperLEDA could not be reached. Somebody may have it on a list I did not see.
- No distance, no speed, no spectrum.
- In the crowded sky every single test is weak to middling. Together they are clear.

## Whose pictures

DECaPS DR2 (Saydjari and others 2023), SPHEREx (NASA/JPL-Caltech, public pictures served by IRSA), Digitized Sky Survey (UK Schmidt), VISTA Hemisphere Survey, WISE and the 12 micron map without stars by Meisner and Finkbeiner 2014, SuperCOSMOS H-alpha Survey. Served by the CDS in Strasbourg (hips2fits). Dust map: Schlegel, Finkbeiner and Davis 1998. NASA/IPAC Extragalactic Database.

Code in [code](code).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
