# Seen live, never registered

The Zwicky Transient Facility (ZTF) sends out a public alert whenever something new lights up. Computers sort these alerts, and most supernovae among them soon stand in the official register, the Transient Name Server (TNS). Some never do. I am going through the alerts of 2018 to 2026 to find those. This page is new and will grow. Two of them now, because one can still be seen.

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

## What is not proven

Nobody took a spectrum of either, as far as I know. They stay *probable*. The ZTF team may have both in its own files. If you know of an earlier report, please open an issue and I will credit it.

---

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: ZTF alerts through the ALeRCE broker, Gaia DR4 (ESA/Gaia/DPAC), Transient Name Server, NED, SIMBAD, IRSA dust maps. Colour pictures: Legacy Surveys / D. Lang (Perimeter Institute) and Pan-STARRS1.
