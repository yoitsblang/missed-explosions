# Asteroids in the register of exploding stars

The Transient Name Server is the official register of new lights in the sky. I worked out where the known asteroids stood at the minute of each of its 217,846 entries since 2013. **1,782 entries turned out to be asteroids that happened to pass by.** Seven of them are the dwarf planet Eris. In 49 cases it took two different asteroids to make one "supernova". And three real supernovae carry the wrong year in their name, because an asteroid was taken for their first light.

![Eris and its seven entries](eris.png)

## Some well-known visitors

| Object | What it is | Distance from the Earth (Earth-Sun = 1) | In the register as |
|---|---|---|---|
| (136199) Eris | dwarf planet, almost as big as Pluto | 95 | [AT 2018ghn](https://www.wis-tns.org/object/2018ghn), [AT 2018gkv](https://www.wis-tns.org/object/2018gkv), [AT 2018gtd](https://www.wis-tns.org/object/2018gtd), [AT 2018gxg](https://www.wis-tns.org/object/2018gxg), [AT 2018ikz](https://www.wis-tns.org/object/2018ikz), [AT 2018imz](https://www.wis-tns.org/object/2018imz), [AT 2018kio](https://www.wis-tns.org/object/2018kio) |
| (136108) Haumea | dwarf planet shaped like an egg | 50 | [AT 2019bae](https://www.wis-tns.org/object/2019bae) |
| (55636) 2002 TX300 | icy body beyond Neptune, broken off Haumea | 43 | [AT 2021vlr](https://www.wis-tns.org/object/2021vlr), [AT 2021vug](https://www.wis-tns.org/object/2021vug), [AT 2021wgd](https://www.wis-tns.org/object/2021wgd), [AT 2022slw](https://www.wis-tns.org/object/2022slw), [AT 2022trr](https://www.wis-tns.org/object/2022trr) |
| (145452) Ritona | icy body beyond Neptune | 40 | [AT 2021suw](https://www.wis-tns.org/object/2021suw), [AT 2023lox](https://www.wis-tns.org/object/2023lox), [AT 2023mfl](https://www.wis-tns.org/object/2023mfl), [AT 2023mfb](https://www.wis-tns.org/object/2023mfb), [AT 2023zag](https://www.wis-tns.org/object/2023zag) |
| (55565) Aya | icy body beyond Neptune | 45 | [AT 2022achi](https://www.wis-tns.org/object/2022achi) |
| (2060) Chiron | half asteroid, half comet, with rings, between Saturn and Uranus | 19 | [AT 2018klf](https://www.wis-tns.org/object/2018klf) |
| (137) Meliboea | one of the larger asteroids, about 130 km | 1.6 | [AT 2024vid](https://www.wis-tns.org/object/2024vid) |
| (5490) Burbidge | carries the name of Margaret and Geoffrey Burbidge, who helped show that stars and supernovae make the elements | 2.1 | [AT 2023ohs](https://www.wis-tns.org/object/2023ohs) |
| 2018 NB | small rock, 32 million km from the Earth that night | 0.2 | [AT 2018geb](https://www.wis-tns.org/object/2018geb) |

All 1,782 are in [list.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/asteroids_in_register/list.csv).

## How does an asteroid get in?

A survey knows that asteroids move. So it usually waits until it has seen a new light twice at the same place. There are three ways around that:

1. **It hardly moves.** Seen from the moving Earth, every asteroid stands still for a few days now and then, and the far ones like Eris always crawl. 558 of the 1,782 moved less than 3″ an hour. Two pictures half an hour apart show them at the same place.
2. **It was seen only once.** 476 entries rest on a single ZTF picture. Most of them came from ALeRCE, whose program judges a new light from its very first picture, to catch supernovae young.
3. **Two different asteroids.** This one surprised me. On 7 August 2026 the asteroid Fitzsimmons crossed a certain spot, and one night later asteroid 1998 SC61 crossed the same spot, to within a tenth of an arcsecond. Seen twice, same place: [AT 2026zhk](https://www.wis-tns.org/object/2026zhk). It happened at least 49 times. At 7 more places the second asteroid came by a year or more after the entry was filed. All 56, night by night, are in [two_asteroids.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/asteroids_in_register/two_asteroids.csv).

![Two asteroids, one entry](two.png)

*The slanted path is Fitzsimmons, which was almost standing still. The small waves come from the turning Earth.*

## Real supernovae with a wrong birthday

Sometimes a star really does explode, years later, at a spot an asteroid once crossed. The register then takes the asteroid as the first sighting, and the supernova gets the asteroid's year. I found 15 such cases. Three have been confirmed as supernovae of type Ia. That kind rises for about three weeks, not for two years.

![Three supernovae](birthdays.png)

| Entry | Type | Asteroid | Asteroid's night | The real event (ZTF) | Brightest |
|---|---|---|---|---|---|
| [SN 2023aeev](https://www.wis-tns.org/object/2023aeev) | SN Ia | (177561) 2004 FN105 | 2023-10-06 | 2025-10-30 to 2025-12-21 | 17.48 |
| [SN 2023aeej](https://www.wis-tns.org/object/2023aeej) | SN Ia | (17569) 1994 LB8 | 2023-07-30 | 2025-08-16 to 2025-09-25 | 18.55 |
| [SN 2023aefw](https://www.wis-tns.org/object/2023aefw) | SN Ia | (197269) 2003 WJ93 | 2023-06-17 | 2026-04-02 to 2026-05-21 | 18.34 |
| [AT 2025anad](https://www.wis-tns.org/object/2025anad) | none | (123804) 2001 BA60 | 2025-07-23 | 2026-08-21 to 2026-11-22 | 18.8 |
| [AT 2025amnn](https://www.wis-tns.org/object/2025amnn) | none | (114440) 2003 AB14 | 2025-07-28 | 2026-06-08 to 2026-06-16 | 19.51 |
| [AT 2023aeeg](https://www.wis-tns.org/object/2023aeeg) | none | (3348) Pokryshkin | 2023-04-26 | filed 2025-07-16 (ATLAS, WFST) |  |
| [AT 2022aeyu](https://www.wis-tns.org/object/2022aeyu) | none | (71887) 2000 WW | 2022-04-08 | 2025-02-18 to 2025-03-05 | 19.69 |
| [AT 2022aezw](https://www.wis-tns.org/object/2022aezw) | none | (453386) 2009 CH1 | 2022-04-25 | 2025-12-11 to 2025-12-17 | 19.07 |
| [AT 2021aief](https://www.wis-tns.org/object/2021aief) | none | (877454) 2010 HM100 | 2021-02-11 | 2026-11-27 to 2026-12-24 | 18.4 |
| [AT 2020afiu](https://www.wis-tns.org/object/2020afiu) | none | (146227) 2000 WA71 | 2020-02-15 | 2025-11-28 to 2025-12-18 | 18.75 |
| [AT 2020afir](https://www.wis-tns.org/object/2020afir) | none | (63295) 2001 DY101 | 2020-09-07 | 2025-09-12 to 2025-09-17 | 19.43 |
| [AT 2020afhg](https://www.wis-tns.org/object/2020afhg) | none | (127173) 2002 GT155 | 2020-02-21 | 2024-01-13 to 2024-03-05 | 19.09 |
| [AT 2019aaxg](https://www.wis-tns.org/object/2019aaxg) | none | (103216) 1999 XT261 | 2019-10-06 | 2025-12-06 to 2025-12-21 | 17.9 |
| [AT 2019aavy](https://www.wis-tns.org/object/2019aavy) | none | (117696) 2005 EU282 | 2019-11-09 | 2024-11-02 to 2024-12-04 | 19.63 |
| [AT 2019aavk](https://www.wis-tns.org/object/2019aavk) | none | (43373) 2000 WC17 | 2019-11-04 | 2024-08-25 to 2024-09-09 | 19.77 |

This matters for two reasons. Some stars do flare up years before they explode, and people search old data for that. An asteroid at the right spot looks just like it. And an entry with an old year is easy to skip.

It can also split one explosion in two. If ZTF files first, with the asteroid's date, every later report lands under the wrong year. If another survey files first, with the right year, the register does not see that ZTF's old date belongs to the same thing, and makes a second entry. That happened to five of the 15:

| Entry with the asteroid's year | The same explosion with its real year | Distance |
|---|---|---|
| AT 2021aief | SN 2026alvk (type Ia, December 2026) | 0.2″ |
| AT 2019aaxg | SN 2025afth (type II, December 2025) | 0.5″ |
| AT 2020afiu | AT 2025afhs | 0.3″ |
| AT 2020afir | AT 2025akxw | 0.4″ |
| AT 2019aavy | AT 2024afve | 0.1″ |

*Corrected on 26 December 2026: an earlier version of this page said that AT 2021aief had no type yet. It is SN 2026alvk, and that one had been typed.*

At least 15 more confirmed supernovae have a first date that is more than 200 days too early, but there I find no asteroid. For SN 2020afhf the early point looks like a camera fault, for SN 2022aese it was even a dimming. The names: SN 2013ld, 2017kdk, 2018lqj, 2018lrd, 2018ltk, 2018lyg, 2018lzr, 2018mbr, 2020afhf, 2021aicz, 2022aese, 2022aeyw, 2023aegg, 2023aego, 2025andd. (For 2017kdk I could not check the date myself. SN 2013ld, which is SN 2021rgw, was noticed before me by [Terwel and others, 2025](https://arxiv.org/abs/2503.19558).)

## How sure is it?

![Offsets, and the same test two days later](target.png)

- **Place.** The usual distance between entry and asteroid is 0.4″. I counted only those within 2″, with the brightness right to about a magnitude. If I do the same with the asteroids where they stood two days later, about 11 are left instead of 1,741. So roughly ten of the 1,782 may be chance.
- **They were gone the next night.** Of the 1,370 with a ZTF history, 1,266 were seen on one night only. Among 1,428 other ZTF entries that is 8 in 100.
- **Second opinion.** For 31 cases I asked NASA's calculator (JPL Horizons), including Eris, the three supernovae and nine of the doubles. It agreed on all of them. (Meliboea looks 5″ off there, because I asked for the view from Palomar and that picture was taken by MASTER.) SkyBoT in Paris agrees on Eris too.
- **An independent check.** A second AI (Gemini) wrote its own program without seeing mine and checked 60 random entries, all of Eris, 15 of the doubles and the three supernovae: all confirmed. Among 40 entries that are not on my list it found no missed asteroid. It also found the mistakes that are now corrected here.
- **Left out.** One supernova, SN 2019ww, has an asteroid close by that was a hundred times too faint. That is chance. I also left out about 35 entries from telescopes whose location I did not look up, and I did not test comets.
- **I cannot see everything.** The page of a single entry may already carry a remark that it is an asteroid. I only have the public table.

## Is that a lot?

Less than 1 in 100. It was most common in 2019 (502 of 19,742) and has been rare since 2024 (235 of 80,700). Who sent them in: ZTF 893, ALeRCE 509, Pan-STARRS 201, others 179. This is not meant as blame. Those teams have found tens of thousands of real ones, and speed is what the register is for.

**My own lists** went through the same test. Of about 5,800 ZTF objects in them, none is an asteroid, but six had one as their first or last sighting. In the published entries that point was already cut off. One flare I had thrown out as "not like a supernova" (ZTF19actsuzt) looked odd only because an asteroid had crossed it seven months earlier.

## Check your own

[check.py](check.py) asks SkyBoT which known asteroids were near your place at your minute. It needs only Python and the internet.

```
python check.py 26.3009434 -2.0930966 "2018-09-10 09:04:19"
```

## Has this been done before?

That asteroids get into supernova searches is well known, and every survey filters for them (for example [Carrasco-Davis and others 2021](https://arxiv.org/abs/2008.03309) for ALeRCE). I did not find a count or a list for the register, or anyone who mentions Eris, the double asteroids or these supernovae (search of 26 December 2026). If you know of one, please open an issue and I will credit it.

*Register: state of 26 December 2026. Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed. Orbits: Minor Planet Center, moved through time with the pull of the Sun, the planets and the Moon (JPL ephemeris DE440). Light curves: ZTF through the ALeRCE broker. Checks: JPL Horizons and SkyBoT (IMCCE).*
