# A star magnified by gravity in autumn 2025: ZTF25aarbdxd

**Place (J2000):** 19:07:40.42 +04:48:43.8 (286.91842, +4.81218), in the constellation Aquila, 1.4 degrees from the middle line of the Milky Way.

A faint star in the Milky Way slowly grew brighter through the summer of 2025, was brightest around 24 October 2025, and went back down just as smoothly. That is what happens when something heavy, usually another star that is too faint to see, passes almost exactly in front of a star. Its gravity bends the light and works as a magnifying glass. Astronomers call it a microlensing event. I found this one while looking for supernovae, and I could find it on no list.

![Light curve](light_curve.jpg)

*Top: seven years of ZTF measurements, 2018 to 2025, and my own measurements on ZTF photos of 2024 and 2026. Bottom: only the extra light, from ZTF's alerts.*

## Why I think it is a lens

- **It happened once.** In more than 900 public ZTF measurements in red light since 2018, the star did nothing until spring 2025. On ZTF photos from March to early October 2026 it is back at the level of 2024 (1.04 ± 0.03 times).
- **The shape fits.** The rise and the fall mirror each other. A simple lens fits the 58 nightly points as well as it could (chi² 27 for 58 points). The curve of an explosion, which rises fast and fades slowly, fits about nine times worse.
- **The colour stayed the same.** The extra light had the same colour, within the errors, on all ten nights with both green and red light. Gravity bends all colours alike. Most stars that flare change their colour.
- **It is at the place of a star.** The Gaia satellite has a star of magnitude 17.05 there, 0.16″ from the flare (Gaia DR3 4293431797974029824). A second star, of magnitude 16.86, stands 1.7″ away, and ZTF sees both as one.
- **The same search finds the known ones.** I tried the lens curve on 4,253 unregistered ZTF alert objects. Fifteen fitted clearly better as a lens. Eleven of them are lensing events already known from papers or from the OGLE survey. This is the clearest one of the other four.

## What came out

| | |
|---|---|
| Brightest | 24 October 2025 (MJD 60972.7, give or take a day) |
| Extra red light then | magnitude 16.4, so the two stars together looked about twice as bright as usual |
| How long it lasted | The lens needed at least 35 days to cross its own zone of influence (the "Einstein time"). About 45 to 75 days if most of the light of the star at the place belongs to the magnified star. More than 100 days is possible if a fainter star was magnified |
| How strong | roughly 2 to 5 times if it was the star seen there, more if it was a fainter one |

## What is not proven

- Nobody took a spectrum, as far as I know, and there are no measurements between 11 November 2025 and March 2026, when the Sun was in the way.
- The two stars are blended in ZTF, so how much light belongs to which is unknown. That is why the time and the strength are only ranges.
- A rare kind of flaring star could look alike. A second rise at the same place would rule out a lens.
- "On no list" means: not in the Transient Name Server (list of 26 December 2026), not among 9,475 published positions of lensing events that I collected (OGLE's early warning lists of 2018 to 2026, and the ZTF papers by [Mróz and others 2020](https://arxiv.org/abs/2001.09584), [Rodriguez and others 2022](https://arxiv.org/abs/2112.07684), [Medford and others 2023](https://arxiv.org/abs/2201.08335) and [Zhai and others 2024](https://arxiv.org/abs/2311.18627)), not in the variable star index VSX, and nothing under its name on the web. The SIMBAD database did not answer when I asked. I could not look into the target lists of teams that follow such events up, such as BHTOM. ZTF itself sent the alerts, from 23 June 2025 on, so the ZTF team may know it.

If you know of an earlier report, please open an issue and I will credit it. The measurements are in [measurements.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/gravity_lens/measurements.csv).

---

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: ZTF alerts through the ALeRCE broker, ZTF light curves and photos (IRSA), Gaia DR3 (ESA/Gaia/DPAC), OGLE Early Warning System.
