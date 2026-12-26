# Missed explosions

Star explosions, most of them of 2013 to 2019, that sit in public survey data and that I could find reported nowhere. Most come from the fourth data release of ESA's Gaia satellite (2 December 2026), the others from the Zwicky Transient Facility (ZTF) in California.

| Folder | What is in it |
|---|---|
| [supernovae](supernovae/README.md) | 211 probable supernovae in other galaxies, 2014 to 2019 (46 of them also caught by a telescope in Chile): places, dates, light curves, pictures, and a direct count of how many explosions the surveys missed in the bright middles of galaxies |
| [supernovae/slow](supernovae/slow/README.md) | S190, a probable supernova that lost only half a magnitude in its first 356 days in Gaia's data (2014 to 2016), with a late infrared glow. Three telescopes saw it in visible light and a fourth in infrared |
| [hidden_2018](hidden_2018/README.md) | 231 probable supernovae of 2018 that got baked into ZTF's own master pictures, so that the survey only ever saw them as missing light. The Gaia satellite saw 41 of them too, for a short time. H26 shone at the same time as another one in the same galaxy |
| [filed_as_stars](filed_as_stars/README.md) | 82 probable supernovae of 2018 and early 2019 that a catalogue lists as variable stars, 58 of them new here. The brightest, F1, lit up a galaxy 370 million light-years away |
| [never_registered](never_registered/README.md) | 417 probable and 950 possible supernovae of 2018 to 2026 that ZTF sent alerts about while they shone, but that never reached the official register. 746 of them I found reported nowhere, the others are in public tables of 2021 to 2026. **One, ZTF26acjfgyc, can still be seen (25 December 2026)** |
| [torn_stars](torn_stars/README.md) | 24 flares in the centres of galaxies that may be stars torn apart by giant black holes, none of them in the official register, eleven of them found on no list at all. One, ZTF19aalxxmt, was followed by a glow of warm dust and by soft X-rays that faded. **ZTF22aauudjn may still be shining** |
| [soft_xrays](soft_xrays/README.md) | **New.** Quiet galaxies that lit up in very soft X-rays in 2020 and 2021, the sign of a star torn apart by a giant black hole. In seven of them the centre also flashed in visible light. The clearest one, J0648, is on no list that I know of |
| [flared_twice](flared_twice/README.md) | A small quiet galaxy whose centre lit up in spring 2019 and again in December 2020: perhaps a star torn apart bit by bit by a giant black hole, perhaps two unrelated events |
| [slow_lights](slow_lights/README.md) | Three lights of 2018 that lasted far longer than a normal supernova. One, at the centre of its galaxy, stayed bright for at least nine months with two humps. The other two sit beside the centre |
| [erupting_star](erupting_star/README.md) | Not an explosion, but found on the way: a probable young star that erupted in 2012, 2016, 2019/20 and 2023, on a clock of about 3.6 years. **If it keeps the beat, the next eruption starts around 22 February 2027** |
| [gravity_lens](gravity_lens/README.md) | Also found on the way: a star in the Milky Way that grew brighter and fainter again in autumn 2025, probably because something heavy passed in front of it and its gravity worked as a magnifying glass |
| [nova-scuti-2013-14](nova-scuti-2013-14/README.md) | A probable nova in our own galaxy that went off between September 2013 and April 2014 |

**Read this first.** "Reported nowhere" means: not in the lists named on each page, on the date given there. Gaia's own automatic classifier had already put the label "SN" on 126 of the 211 supernovae, and the older one (Gaia DR3, June 2022) on 89 of them, without anyone reporting them one by one. Six events of the first version were taken out again on 25 December 2026, one of them because it was a supernova known since 2015; the [page](supernovae/README.md) says which and why. Nobody took a proper spectrum of any of these supernovae while they were bright, as far as I know, and now nobody can. So they stay *probable*, and a careful reader should treat the list as candidates.

Others are working through the same data. Noel McDermott registered six Gaia DR4 supernova candidates at the Transient Name Server on 14 December 2026 ([AstroNote 2026-378](https://www.wis-tns.org/astronotes/astronote/2026-378)), and Deepnil Ray, Phuong Cao, Simonluca Landi and others have registered several hundred more since. Events they already registered are left out here. On 26 December, a day after my list went out, Noel McDermott registered eight that are also on it (S12, S64, S66, S67, S97, S117, S134 and S141). If I missed one, please open an issue and I will credit it.

`code/` holds the main programs as they were run. They expect a local copy of the public data and are there to be read, not as a finished tool.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: ESA/Gaia/DPAC (Gaia DR4), 2MASS extended sources, NED, Transient Name Server, Open Supernova Catalog, Gaia Science Alerts, Pan-STARRS1, NEOWISE, ZTF (also through the ALeRCE broker and the SNAD light curve service), VSX, Milliquas, SIMBAD, eROSITA-DE DR1 and DR2, DESI DR1, SDSS, the Catalina survey, the MASTER network, Dark Energy Camera photos from the NOIRLab Astro Data Archive, SkyMapper DR4. Galaxy pictures: Legacy Surveys / D. Lang (Perimeter Institute); in the north and in crowded fields unWISE / NASA/JPL-Caltech / D. Lang (Perimeter Institute).
