# Seen live, never registered

The Zwicky Transient Facility (ZTF) in California sends out a public alert whenever something new lights up. Computers sort these alerts, and people pass the good ones on to the official register, the Transient Name Server (TNS). Many never get there. I went through the alerts of 2018 to 2026 to find those.

**885 flares that look like supernovae have no entry in the register: 348 probable ones and 537 possible ones.**

523 of the 885 are not new as candidates: they are in the public table of [Garretson and others 2021](https://arxiv.org/abs/2112.10766), who sorted ZTF light curves by computer. For those, new here are the checks, the pictures and the fact that nobody registered them. The other **362** (92 probable, 270 possible) I could find reported nowhere.

![Highlights](highlights.jpg)

*Six that are not in the table of Garretson and others. Dots: measured brightness, in green and red light. Small triangles: nights on which ZTF looked and saw nothing. The place is in the corner of the two white lines.*

## The brightest of the probable ones that I found nowhere else

| ZTF name | Place (J2000) | Brightest seen | Magnitude | Nights |
|---|---|---|---|---|
| ZTF18abivoni | 22:09:05.55 +52:52:07.6 | 2018-07-28 | 17.4 (r) | 38 |
| ZTF20acxlvdb | 22:29:27.78 +50:49:47.9 | 2020-12-23 | 17.6 (r) | 21 |
| ZTF20abjobkp | 18:30:30.55 +06:53:24.4 | 2020-07-14 | 18.1 (r) | 13 |
| ZTF22aaqpwef | 21:42:46.29 +41:49:36.6 | 2022-07-06 | 18.4 (r) | 27 |
| ZTF25abmhgez | 18:50:11.48 -22:02:58.4 | 2025-08-27 | 18.6 (r) | 11 |
| ZTF22aanmbrz | 02:40:26.59 +41:02:29.7 | 2022-06-14 | 18.8 (r) | 17 |
| ZTF26aavkqlv | 19:30:04.50 -17:10:26.2 | 2026-05-14 | 18.8 (r) | 24 |
| ZTF20abfuqqi | 18:08:44.59 +24:01:54.8 | 2020-07-01 | 18.8 (r) | 34 |
| ZTF23aaxgkci | 22:24:06.66 +51:24:37.4 | 2023-08-31 | 18.9 (r) | 38 |
| ZTF25abvqfzw | 07:30:20.22 -07:43:51.2 | 2025-10-13 | 18.9 (r) | 10 |
| ZTF22abgwgfq | 20:10:24.55 +21:51:42.7 | 2022-09-21 | 18.9 (r) | 14 |
| ZTF22abiqdyr | 00:30:02.86 +61:38:35.7 | 2022-10-06 | 19.0 (r) | 13 |
| ZTF26abxpftt | 10:20:37.91 +25:15:44.7 | 2026-10-03 | 19.0 (r) | 11 |
| ZTF19abhithl | 02:55:43.44 +44:28:40.9 | 2019-08-05 | 19.0 (r) | 14 |
| ZTF18aarbbiu | 18:00:36.08 +20:36:57.6 | 2020-06-19 | 19.1 (r) | 22 |

Three to look at:

- **ZTF20acxlvdb** has the light curve of a type Ia supernova: up in 11 days, down faster in green than in red, and a shoulder in red light about two weeks later. It lies 6 degrees from the middle line of the Milky Way.
- **ZTF23aaxgkci** kept the same red brightness for about 100 days while its green light faded. That is what a big, hydrogen-rich star does when it explodes (type II-P). It sits on a thin galaxy seen from the side.
- **ZTF23aamlpnx** (in the second list, because its rise was not seen) was at magnitude 17.3 when ZTF first caught it on 29 May 2023. It faded over four months like a type Ia supernova. A red dwarf star of our own galaxy happens to stand 1.8″ beside it, which may be why nobody took notice. It lies in no galaxy that I can see.

## Still visible: ZTF26acjfgyc

**Place (J2000):** 06:19:51.49 +29:11:40.3 (94.96456, +29.19454), in the constellation Auriga.

![ZTF26acjfgyc](ZTF26acjfgyc.jpg)

- **What:** a probable supernova on the edge of a tilted disc galaxy, LEDA 1858647 (WISEA J061951.28+291138.2), 3.5″ from its centre.
- **When:** ZTF saw nothing there in the first weeks of November 2026, and new light from 29 November on. It was brightest around 8 December, at about magnitude 19.3 in red light. On 20 December it was at 19.8 and fading.
- **How sure:** ZTF measured it 24 times on 12 nights, in green, red and infrared light. The difference pictures show one sharp dot. ALeRCE's classifiers call it a transient (0.98), one of them a type Ia supernova (0.86). Two others, which look only at the first picture, call it "bogus". I think they are wrong, because the dot is there night after night.
- **How far:** NED gives the galaxy a redshift of 0.085, estimated and not measured from a spectrum. That is about 1.1 billion light-years. With the dust of our own galaxy taken off, the explosion then has a true brightness of about −19.4, which is usual for type Ia.
- **Not in the register:** no entry within 60″ in the full list of 25 December 2026 nor in the hourly additions of that day up to 22:00 UT.

If you can take a spectrum: it is fading, so soon is better. The measurements are in [ZTF26acjfgyc.csv](ZTF26acjfgyc.csv).

## Missed in 2018: ZTF18abivoni

**Place (J2000):** 22:09:05.55 +52:52:07.6 (332.27311, +52.86878), in Lacerta, behind the band of the Milky Way.

![ZTF18abivoni](ZTF18abivoni.jpg)

- **What:** by its light curve a type Ia supernova. It reached magnitude 17.35 in red light around 30 July 2018. ZTF followed it from 19 July to 15 September on 38 nights. The red light has the second hump some 25 days after the maximum that is typical of this type.
- **A second telescope saw it.** The Gaia satellite passed the place five times: at magnitude 17.97 on 22 July, 18.6 on 31 August and 19.4 on 16 September 2018. The satellite's catalogue has no light there on any other pass. The source is Gaia DR4 2004442377867965312, 0.05″ from ZTF's place.
- **How far:** nobody measured it. Dust of the Milky Way dims this direction by about 1.4 magnitudes in red light. A normal type Ia of this brightness is then about 300 to 350 million light-years away. Pan-STARRS shows a faint smudge beside the spot that may be its galaxy, between four bright stars. Those stars and the dust may be why nobody took notice.
- **Not in the register:** nothing within 60″ in TNS, the Open Supernova Catalog, the Gaia alerts or the ZTF Bright Transient Survey, and it is not in SIMBAD nor in the catalogue of [Garretson and others 2021](https://arxiv.org/abs/2112.10766).

## How they were found

1. The [ALeRCE](https://alerce.science) broker lists 47,671 ZTF alert objects whose light curve its computer calls "transient". 17,840 of them are not in the register and were not on my own lists.
2. 4,253 of these have at least 10 alerts over 15 to 400 days. 1,649 show **one** clean flare that rises and fades like an explosion.
3. Known variable stars (VSX), active galaxies (Milliquas and infrared colours), places where Gaia, the Legacy Surveys or Pan-STARRS see a permanent star, and objects already published as something else were taken out.
4. I looked at every remaining light curve and picture. 245 were too weak to say anything, 49 looked like outbursts of a star in our own galaxy.
5. "Probable" means: seen on at least 8 nights, both the rise and the fall seen by at least half a magnitude, nothing point-like at the place before, and not in front of the Andromeda galaxy, where ordinary novae look alike. The rest is "possible".

## How good is this method?

I tested it on objects from the same alert list whose nature is known from a spectrum.

- **Supernovae get through.** 366 of 400 random ones passed the light curve test. I mixed 60 of those with 42 other things, hid the names, and sorted them by eye. 57 of the 60 were kept.
- **Outbursts of stars in our own galaxy do not.** None of 70 dwarf novae ended up in the "supernova" pile.
- **Some other things do.** Of 128 things that are neither supernovae nor stars torn apart by black holes, 13 were kept: five eruptions of very massive stars, three merging-star or similar red outbursts, three active galaxy cores, one nova in the Andromeda galaxy and one whose spectrum showed only the galaxy. There are few of these compared with supernovae (199 against 8,736 in the register's part of the list), but some will be in my list, and I cannot say which.
- **Stars torn apart by a black hole** (tidal disruption events) pass almost always. 132 of the 514 events with a measured distance to a galaxy core are within 0.4″ of it, so any of those could be such a flare or an active core.

466 have a galaxy whose distance is known or can be estimated. Their true brightness is −19.3 in the middle, and two thirds lie between −20.1 and −18.0. That is what supernovae have. Most of these distances are estimated from the galaxy's colours, so single values can be well off.

One more check is still running: whether the place also got brighter at other times in ZTF's archive of finished measurements. 146 of the 885 are done. 58 were quiet, 72 are too faint there to tell, and 16 had other bright nights, so they went to the "possible" list. The column `quiet_outside_the_flare` is empty where the check has not been made.

## What is not proven

- Nobody took a spectrum of any of these, as far as I know. They stay *probable* or *possible*.
- "In no register" means: not in the full TNS list of 26 December 2026, 0:00 UT, neither by ZTF name nor within 5″. "Reported nowhere" also covers the Open Supernova Catalog, the ZTF Bright Transient Survey, the two public type Ia samples of the ZTF team, the SNAD lists, the CBAT list, and SIMBAD, which did not answer for about a hundred of the 885. The ZTF team may well have many of them in its own files.
- For 328 there is no deep picture of the place in the Legacy Surveys. There I could only look at the Pan-STARRS or shallower ones, and a faint star may hide.
- The years are uneven: 2018: 83, 2019: 215, 2020: 316, 2021: 57, 2022: 77, 2023: 57, 2025: 58, 2026: 22. That says something about ALeRCE's list, which has nothing for 2024, and not about how many were missed.

## Who was first

- ZTF discovered every one of these. ALeRCE's computer called them transients. What I add is the comparison with the register, the checks and the sorting.
- [Garretson and others 2021](https://arxiv.org/abs/2112.10766) have 523 of them. They are marked in the lists and with (G) on the picture pages.
- Phuong M. Cao, Anna Cao, Alex Cao and Ayan Mitra are registering ZTF objects of 2026 right now. One of my candidates, ZTF26abxjkem, became AT 2026aqgu through them on 25 December 2026, so I took it out. 80 of the 885 are from 2025 and 2026 and may follow.

If one of these is on a list I did not check, please open an issue and I will credit it.

## The files

- [list.csv](list.csv): the 348 probable ones, newest first
- [possible.csv](possible.csv): the 537 possible ones
- [light_curves.csv](light_curves.csv): all ZTF alert measurements of both lists
- `probable_01.jpg` to `probable_09.jpg` and `possible_01.jpg` to `possible_14.jpg`: light curve and picture of each one, 40 to a page, in the order of the lists. Yellow dots are infrared light.
- [left_out.csv](left_out.csv): what I took out, and why

---

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: ZTF alerts through the ALeRCE broker, ZTF light curves (IRSA), Gaia DR4 (ESA/Gaia/DPAC), Transient Name Server, NED, SIMBAD, VSX, Milliquas, IRSA dust maps. Colour pictures: Legacy Surveys / D. Lang (Perimeter Institute) and Pan-STARRS1.
