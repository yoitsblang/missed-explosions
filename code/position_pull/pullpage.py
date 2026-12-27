import json,csv,os,numpy as np
P='../../'; Q=json.load(open('qmap.json')); B=json.load(open('qbins.json')); C=json.load(open('abins.json')); D=list(csv.DictReader(open(P+'drift.csv')))
nq=len({v[7] for b in B.values() for v in b}); na=len({v[7] for b in C.values() for v in b}); n=sum(map(len,B.values()))+sum(map(len,C.values())); f=lambda x:f'{x:,}'
U=[(Q[f'after{q}up'],q) for q in range(64) if f'after{q}up' in Q]; U.sort(key=lambda x:-abs(x[0]['e'])); T='\n'.join(f"| {q} | chip {q//4+1}, quadrant {q%4+1} | {abs(m['e']):.2f}″ {'east' if m['e']>0 else 'west'} | ± {m['ee']:.2f} | {100*m['farE']:.0f}% | {100*m['farN']:.0f}% | {m['quasars']} |" for m,q in U[:14])
weak=sum(abs(m['e'])<.1 for m,q in U); O=[x for x in json.load(open('nuc3.json')) if abs(x[6])>=.25 and abs(x[3])>=.4 and x[9]<21.5]
with open(P+'our_own.csv','w',newline='',encoding='utf8') as h:
    w=csv.writer(h); w.writerow('ztf_object list rcid seen_east_arcsec seen_north_arcsec core_over_extra usual_pull_east pull_5pct pull_95pct'.split()); [w.writerow([x[0],x[1],x[2],x[3],x[4],x[5],x[6],x[7],x[8]]) for x in O]
t=f"""# The camera that moves lights sideways

The Zwicky Transient Facility (ZTF) photographs the northern sky every few nights and sends out a public alert for every new light. Each alert has a position. People use it to decide what a light is: exactly in the middle of a galaxy it may be a star torn apart by the central black hole, beside the middle it is probably a supernova.

I found that these positions are off in two ways. Both are small, both follow a fixed pattern, and both can be corrected.

**1. The pull.** Since a change to the camera on 23 October 2019, a light that appears on top of something brighter is placed too far east or too far west. How far depends on which of the 64 quarters of the camera took the picture. On the worst half of the worst chip it is typically half an arcsecond.

**2. The slide.** All positions drift slowly across the sky, by 4 to 10 thousandths of an arcsecond a year. The drift is the average motion of the stars, turned around. On top of a bright core it is several times larger, and by 2026 it has grown to about a sixth of an arcsecond, in some parts of the sky a quarter.

*The cause of the pull was not found by me.* L. Lacroix, N. Regnault and others described it in [2025](https://arxiv.org/abs/2509.04073) (section 6.1): since the readout of the camera was changed, some electric charge is left behind and arrives late, so stars look shifted along the readout direction, depending on how bright they are. They looked at the brightness and shape of stars. What I add is what it does to the positions in the public alerts, quarter by quarter. I found no earlier description of that, nor of the slide in the alerts.

## The pull

![Map of the camera](map.png)

The test: quasars and active galaxy cores flicker all the time, and their flicker always comes from the same point. So every alert from one of them should sit exactly on it. I took {f(nq)} quasars and {f(na)} active cores of galaxies, {f(n)} alerts in all, and compared each alert with the position measured by the Gaia satellite.

![Quasars that flicker](quasars.png)

*Each dot is one alert, the cross is the true place. On chip 6 a quasar that gets brighter seems to jump to one side, and one that gets fainter jumps to the other. North-south nothing happens.*

The worst quarters, for a new light that is 1.5 to 6 times fainter than the core it sits on:

| rcid | Place in the camera | Usual pull | Error | Alerts more than 0.5″ off, east-west | the same, north-south | Cores used |
|---|---|---|---|---|---|---|
{T}

- On {weak} of the 64 quarters the pull is under 0.1″. Before 23 October 2019 it was there too, but three to four times weaker on the worst quarters.
- The two kinds of core agree: quasars, which are points, and active cores in nearby galaxies.
- The fainter the new light is compared with the core, the stronger the pull. A new light far from anything bright is not pulled.
- On the chips with a strong pull it points towards the middle of the chip.

All 64 quarters are in [quarters.csv](quarters.csv), and [pull_table.csv](pull_table.csv) has them split by brightness. To test an alert of your own:

`python where.py 21 20.3 19.6 0.64 -0.08`

(quarter, brightness of the new light, brightness of the core, how far east, how far north). The quarter is the field `rcid` of a ZTF alert. The answer says whether the light could sit in the core after all.

## The slide

![The slide against the motion of the stars](drift.png)

Quasars are so far away that they do not move. In ZTF's alerts they do: a little more every year, and in a different direction in each part of the sky. The orange line is the average motion of the stars in that part, measured by Gaia and turned around. Nothing in it was fitted to the quasars. In all twelve slices of the sky the two stay within 1.3 thousandths of an arcsecond of each other, even where the direction flips.

Why? ZTF finds its way by the stars. Its [handbook](https://irsa.ipac.caltech.edu/data/ZTF/docs/ztf_explanatory_supplement.pdf) (section 6.5.1) and the [paper on its data](https://arxiv.org/abs/1902.01872) (section 3.5.1) say which star list it uses: the first one from Gaia, published in 2016, in fixed tables, one for each quarter of each field. That list has the places of the stars in the year 2015, but for almost all of them no motion. The real stars move on, mostly because the Sun itself travels through the Milky Way. ZTF lays the old map over the new picture, and things that stand still seem to slide backwards.

**A second witness: asteroids.** ZTF also reports positions of asteroids, and their orbits are known to a few thousandths of an arcsecond. In an [earlier project](https://github.com/yoitsblang/asteroid-finds/tree/main/atlas-star-motion) about the ATLAS telescopes, which make the same mistake, I had measured how old the star places of many telescopes are. For ZTF it came out as 5.4 ± 0.6 years in 2019, 7.0 ± 0.2 in 2021, 7.3 ± 0.4 in 2022 and 10.4 ± 1.1 in 2025. That fits a map of 2015, with nothing in common between the two tests except the camera.

The cure is simple: use a newer Gaia list and move each star to the day of the picture.

For a new light alone in the sky this is little, less than a tenth of an arcsecond by now. **Next to a bright core it is multiplied**, just like the pull. ZTF finds new light by subtracting an old picture from a new one, and the two are laid on top of each other with the same old star map. The older the comparison picture, the worse the fit. So cores that brighten, by an amount 1.5 to 6 times fainter than the core itself, are placed farther north every year:

| Year | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|
| Brighter than usual | −0.01″ | +0.02″ | +0.07″ | +0.11″ | +0.12″ | +0.16″ | +0.16″ |
| Fainter than usual | +0.07″ | +0.05″ | +0.01″ | −0.02″ | −0.03″ | −0.06″ | −0.08″ |

Where the stars move fastest to the east (autumn sky) the brightenings sit 0.25″ too far west in 2026, where they move fastest to the west (spring sky) 0.30″ too far east. Part of the second number is the pull, which is towards the east on most quarters. The numbers per slice of sky are in [drift.csv](drift.csv).

In one formula: a light that is *r* times fainter than the core below it is shifted by −(motion of the stars) × [(years since 2015) + *r* × (years since the comparison picture)].

## What it changes

- **Torn stars could be missed.** Searches often demand that a flare sits within about half an arcsecond of the core. On the worst quarters a faint one may fail that test. I looked for signs of it in 129 known torn stars seen by ZTF: 19 lie on the twelve worst quarters, where 24 would be expected. That is no clear lack.
- **Quasars that jump are not double.** 49 quasars whose flicker seemed to jump between two places looked like double quasars or gravitational lenses. Nearly all of the jumps are east-west and on the bad quarters. It is the camera.
- **My own lists.** {len(O)} lights on the page [never_registered](../never_registered/README.md) sit 0.4″ to 0.7″ beside a galaxy core, but the camera alone could have done that. They may be flares of the core instead of supernovae. They are in [our_own.csv](our_own.csv).

## Checked by a second program

Before this page got its final form, I gave the raw data to another AI model (Gemini) with the order to prove me wrong, without showing it my programs. With its own code it found the same pattern: 12 of the 14 quarters in my table are among its 15 worst, most sizes agree within a fifth, and the slide is the same. It also corrected me in three points, and they are built in above: the exact date of the camera change (I had written November), the weaker pull that existed before, and the reversed slide of cores that get fainter. It took out the bending of light in the air as well, which I had not done, and then the star map comes out as one of 2014.5 ± 0.3, and the comparison pictures as from about 2019, just as they should.

The bending of light in the air, wrong positions of quasars, double quasars and doubtful alerts were tested as other explanations. None of them can do it.

## What I did not check

- I have not asked the ZTF team. They may know both effects. The handbook, the data paper and the notes for users of ZTF's photometry do not mention them for alert positions.
- I did not test whether the brightness of faint flares on bright cores is also changed. Lacroix and others say that it is.

## Data

Alerts: ZTF, through [ALeRCE](https://alerce.science/). Positions and motions of stars: Gaia DR3. The code is in [code/position_pull](../code/position_pull).

If you find a mistake or an earlier description, please open an issue and I will correct the page.

*26 December 2026. Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed. This work has made use of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC), and of ZTF through the ALeRCE broker.*
"""
open(P+'README.md','w',encoding='utf8',newline='\n').write(t); print(len(O),nq,na,n,weak,[x[0] for x in O])
