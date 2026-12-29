# writes the public page from the counted numbers
import json,collections,os,shutil,csv,math
import final as Q
R='REPO/misfits/'; os.makedirs(R+'code',exist_ok=True)
D=Q.out; c=Q.c; N=[o for o in D if not o['right_elsewhere']]; ns=sum(o['grade']=='sure' for o in N); np_=len(N)-ns; st=[o for o in D if o['desi_type']=='STAR']; beh=[o for o in D if 'star' in o['kind']]
ps,ag,nd=c['ir passed'],c['ir against'],c['ir no decision']+c['ir no data at the line']; tested=ps+ag+nd
T=f"""# {len(N)} quasars that the biggest sky survey filed as galaxies or stars

A quasar is a giant black hole that swallows gas. The gas glows so brightly that we can see it across most of the universe. DESI, the largest survey of distances ever made, has collected the light of about 1.6 million of them, spread into its colours. A computer program looks at each spectrum and decides: star, galaxy or quasar, and how far away.

Some quasars are too strange for the program. Clouds of iron, magnesium and carbon in front of them cut deep gaps into their light, and what is left over can look like a galaxy. DESI's team knows this and has extra programs that catch most of these cases. I looked at the rest: the bright ones that still stand as "galaxy" or "star" in the public table and in none of DESI's own quasar lists.

**Result: {len(D)} of them are quasars whose distance is wrong in DESI's public table. For {len(N)} I found the right distance nowhere ({ns} sure, {np_} probable). {c['nobody no z anywhere']} of these had no measured distance in any list I checked, although all are brighter than magnitude 20.**

![The same quasars in two orders](two_ways.png)

*Both pictures are made of the same 216 rows, one row for each quasar that I marked as sure. Only the order is different. On the left they are sorted by the distance in DESI's table, and it looks like noise. On the right they are sorted by the distance read from the light itself: magnesium, carbon and hydrogen fall into long lines, because the growing universe stretches their colours more and more toward red.*

## Four that stand out

### Hidden in plain sight

![J1110+3428](bright.png)

J111005.93+342808.7 is a dot of magnitude 17 in Ursa Major. Its redshift is 2.605 (DESI's table says 1.677 and "galaxy"). Lyman alpha, C III] and the gas clouds on the way fit in DESI's spectrum. NASA's SPHEREx sees Paschen beta, another line of hydrogen, at 4.61 micrometres with 8.6 sigma, and that gives 2.596 on its own. In infrared light (K = 13.7) only four of the Sloan quasars at this distance (redshift 2.31 to 2.91) are brighter. From its light near 5100 Å I estimate a total of about 0.8 to 1.7 x 10^48 erg per second, roughly 200 to 400 trillion Suns. The most powerful quasar known, J0529-4351, is given at about 500 trillion. One caution: if a galaxy in front works as a magnifying glass, the true power is smaller. Gaia's fourth data release sees a single sharp point that does not move, so there is no sign of a second image.

### The giant behind the iron curtain

![J1354+3148](giant.png)

J135457.62+314851.4 in Canes Venatici. My first reading of this one was wrong (1.606, and I had marked it as sure). The infrared light showed no hydrogen there. It shows hydrogen at redshift 3.09 instead, and a sudden jump at 1.15 micrometres, exactly where magnesium must stand at that distance. In visible light almost everything is swallowed by iron gas. Only {86} of 49,157 Sloan quasars at this distance (redshift 2.79 to 3.39) are brighter in the infrared K band.

### Gas falling into a black hole

![J2243-1045](falling_gas.png)

J224300.09-104544.1 in Aquarius, redshift 0.9955 from the narrow oxygen and neon lines of its own galaxy. Aluminium, magnesium, helium and hydrogen gas in front of the quasar absorbs light 2,000 km/s on the red side. So this gas moves away from us and toward the black hole. In almost all other quasars with such gas it is blown outward. Hydrogen and helium absorb like this only close to a strong light, so it cannot be a galaxy far in front. A weaker, second cloud in aluminium and magnesium does fly outward (about 2,300 km/s). Hall and others (2013) found 17 quasars with gas on the red side, and Zhou and others (2019, Nature) eight in hydrogen and helium. Falling is the simplest reading; gas that turns around the black hole could look similar. How often this happens is counted on [another page](../falling_gas/README.md).

### A furious wind, filed as a star

![J1152+0636](wind.png)

DESI's table calls J115246.46+063649.4 in Virgo a star. It is a quasar at redshift about 2.39, and gas flies out of it at about 41,000 km per second, 14 percent of the speed of light. Carbon and nitrogen both show the gap at that same speed. My first reading (2.05) was wrong: I had taken a quiet cloud on the way for the quasar itself. The distance rests on one infrared hydrogen line (6.6 sigma), so I call it probable. If it is off by 3 percent, the speed changes by about 9,000 km per second. Winds this fast are rare but known: Rodríguez Hidalgo and others ([2006.05633](https://arxiv.org/abs/2006.05633)) found 40 of them between 10 and 20 percent of the speed of light in Sloan's quasars.

## Twelve more faces

![Poster](poster.png)

## Quasars behind stars

{len(beh)} of the quasars sit so close to a star of our own Milky Way that both lights fell into the same fibre. DESI's table names only the star, or something in between. The star is a few hundred to a few thousand light-years away, the quasar behind it billions. They are marked in the table.

## Two gamma-ray jets

J101948.24+051328.8 and J123444.21-043622.3 have no quasar lines at all. Both shine in radio, and both are the radio sources that Fermi's catalogue of jets names for the gamma-ray sources 4FGL J1019.7+0511 and 4FGL J1234.7-0434, with type uncertain and without a distance. So these are black holes that point a jet at us. The gas of a galaxy stands in their light at redshift 0.617 and 0.528: magnesium, iron and calcium absorb, oxygen glows. If that is their own home, these are their distances. If it is a galaxy in front, they are farther away. The same search through Fermi's other jets without a distance is on [its own page](../jets/README.md).

## How sure is this?

- **The rules came first.** Selection, reading and tests were written down before the spectra were opened. Every later change is in [the log](code/RULES.md) with its time.
- **Blind control.** 60 ordinary DESI quasars were mixed among the spectra I read, without a label. I read 60 of 60 at the right distance.
- **A second telescope.** At the distance I read, hydrogen has to stand at a known infrared colour. SPHEREx had not been looked at before. {ps} quasars show H-alpha there with 5 sigma or more. {ag} speak against, {nd} are undecided (too faint, or no measurement at that colour). In {c['corrected by infrared']} more the infrared light showed hydrogen at another distance. Those readings were mine and they were wrong; the table now has the infrared value. Of the {ag} against, three have a star of our own galaxy in the same light (J0803+3301, J0805+3350, J1510+3516) and one is a jet (J1234-0436, see below): other light drowns the hydrogen line. The fifth, J2243+2444, has clear carbon and magnesium at 1.71 but hardly any hydrogen glow, and I cannot say why. The same test at {c['wrong tested']} deliberately wrong distances passed {c['wrong passed']} times.
- **Without my reading.** A search over all distances finds the same value on its own for {c['free search agrees']} of the {ps}.
- **My mistakes.** {c['misses']} readings turned out to be wrong when I compared them with other lists, with SPHEREx or with infrared colours of stars. They are marked in the last column of the table. In one more case (J0834+3539) my reading was close, but I replaced it by Sloan's 0.136, and the infrared light shows that Sloan is wrong there too. Two of the wrong readings had been marked as sure. More of the "probable" ones without an infrared answer may be wrong.
- **Not perfectly blind.** While building the tool I had seen DESI's (mostly wrong) values for about 40 of these objects. My own programs printed possible distances on each sheet, so a reading is "eye plus program".

## Who knew it before

- **DESI's team** describes this failure in its own papers ([2306.06307](https://arxiv.org/abs/2306.06307), [2208.08517](https://arxiv.org/abs/2208.08517), [2505.01596](https://arxiv.org/abs/2505.01596)). Their extra programs had already caught 3,179 of the 4,439 bright, unmoving points that the main program calls galaxy or star. Those are left out here.
- **Jacob West-Roberts** ([Skydex 1168](https://github.com/macrogrants/skydex/pull/1168), 1191) went through all 27.6 million public DESI spectra for the brightest failures and published eight strange quasars. One of them, J152806+375441, is also in my list and is his find.
- **pharaouk** (Skydex 331, 339) reported single cases as well.
- **For {len(D)-len(N)} of my {len(D)}** somebody already had the right distance: Milliquas (Eric Flesch), Sloan, NED or the rough values of ESA's Gaia. The table names them.
- Searched: DESI's quasar catalogue, Sloan DR20, Milliquas v8, NED, Gaia DR3, Skydex, Zenodo, papers through web search (29 December 2026). SIMBAD could not be reached that night and is still to be checked.

## A second list: {951} quasars that cannot exist

The Sloan survey's public table has the same problem in a stronger form. Its older spectra (SDSS I to IV, still in Data Release 20) contain 990 entries for {951} objects marked "quasar", farther than redshift 5.1, without any warning, that show clear blue light. That is impossible: at such a distance hydrogen on the way swallows all blue light. 277 of them stand in Milliquas with a good distance, and not one agrees with Sloan's value. Many others are ordinary stars. Specialists know that this program is not reliable at large distances, and the hand-checked Sloan quasar catalogue does not contain these errors. But the raw table gives no hint. The list is in [sloan_impossible.csv](sloan_impossible.csv).

## What this does not say

- 419 more of the points had too little signal to judge. {c['no answer or only a limit']} spectra gave no answer or only a lower limit.
- Only the "dark time" part of DESI and its early programs were searched, only points brighter than magnitude 20 with the infrared colour of quasars. There must be many more fainter ones.
- "Billion years" means how long the light travelled, with the usual model of the universe (H0 = 70, 30 percent matter).

## Files

- [misfits.csv](misfits.csv): all {len(D)}, with DESI's value, my value, every other value I found, and the infrared test
- [sloan_impossible.csv](sloan_impossible.csv)
- [code](code/): the programs, [the rules and the log](code/RULES.md), and my readings as they were frozen before the comparison

## Data and thanks

DESI Data Release 1 (CC BY 4.0). SPHEREx (NASA, Caltech, IPAC). DESI Legacy Imaging Surveys. Sloan Digital Sky Survey DR20. Milliquas v8 (Flesch 2023). 2MASS, WISE, Gaia (ESA), NED, VizieR (CDS, Strasbourg, and its South African mirror).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
"""
if __name__=='__main__':
    open(R+'README.md','w',encoding='utf8',newline='\n').write(T); print(len(T)); print(T[1000:1900]); print(len(beh),tested,ps,ag,nd)
