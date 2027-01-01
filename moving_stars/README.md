# Nearby stars in the list of new lights

The Transient Name Server is the official register of new lights in the sky: supernovae, flares, torn stars. **I found that 94 of its entries are no new lights at all. They are 70 ordinary nearby stars that moved.** Among them are some of the closest neighbours the Sun has: Wolf 359 stands in the register three times, Teegarden's Star four times.

![Four stars and their tracks](tracks.jpg)

*Pictures from 2010 to 2014 (Pan-STARRS1), with the star still at its old place. White line: its path, from Gaia's measurements, with a tick for each year (every second year for Luyten's Star). Yellow: entries in the register. Blue: every place where ZTF gave the star a new name.*

## How it happens

Stars move. For most of them it takes centuries to notice, but a few near ones cross the sky by several arcseconds a year. A survey finds new lights by comparing tonight's photo with an old one. A fast star has left its old place in the meantime. So at the new place there is a light that was not there before, and the computer says: new. ZTF gives a new name to everything more than about 1.5″ from the last place, so Wolf 359 has collected 20 ZTF names along its path, Teegarden's Star 19. For 42 of the fast stars I found 234 such names. Nearly all of them never reached the register. A few slipped through.

It is a known trap, and the surveys filter for it. 94 among 218,000 entries is very little. Still, somebody may point a telescope at one, or count them among the unsolved cases: all 94 stand there without a type. (A slower one does have a type, a wrong one, see below.)

## The best-known ones

| Star | What it is | Light-years | Moves per year | In the register as | ZTF names on its path |
|---|---|---|---|---|---|
| Wolf 359, GJ 406 | red dwarf, one of our nearest neighbours | 7.9 | 4.7″ | [AT 2022cml](https://www.wis-tns.org/object/2022cml), [AT 2024dum](https://www.wis-tns.org/object/2024dum), [AT 2024xxb](https://www.wis-tns.org/object/2024xxb) | 20 |
| Epsilon Indi B, GJ 845B | pair of brown dwarfs | 12.1 | 4.7″ | [AT 2025wdf](https://www.wis-tns.org/object/2025wdf) |  |
| Luyten's Star, GJ 273 | red dwarf with planets | 12.3 | 3.7″ | [AT 2023twu](https://www.wis-tns.org/object/2023twu) | 2 |
| Teegarden's Star | red dwarf with planets | 12.5 | 5.1″ | [AT 2020ppj](https://www.wis-tns.org/object/2020ppj), [AT 2023miq](https://www.wis-tns.org/object/2023miq), [AT 2025brr](https://www.wis-tns.org/object/2025brr), [AT 2026rok](https://www.wis-tns.org/object/2026rok) | 19 |
| GJ 1002, LHS 2 | red dwarf with planets | 15.8 | 2.1″ | [AT 2024vlj](https://www.wis-tns.org/object/2024vlj) | 7 |
| GJ 9193, LHS 32 | white dwarf | 21.0 | 2.4″ | [AT 2019swo](https://www.wis-tns.org/object/2019swo) | 4 |
| Ross 619, GJ 299 | red dwarf | 22.1 | 5.2″ | [AT 2020ygo](https://www.wis-tns.org/object/2020ygo), [AT 2022tmq](https://www.wis-tns.org/object/2022tmq), [AT 2023gfj](https://www.wis-tns.org/object/2023gfj), [AT 2025hkk](https://www.wis-tns.org/object/2025hkk) | 19 |
| GJ 1276, LHS 69 | white dwarf | 27.8 | 2.6″ | [AT 2022try](https://www.wis-tns.org/object/2022try), [AT 2026nyt](https://www.wis-tns.org/object/2026nyt) | 8 |
| Ross 695, GJ 465 | red dwarf | 28.9 | 2.6″ | [AT 2024ezy](https://www.wis-tns.org/object/2024ezy) | 3 |
| Gaia DR3 3941342198772052352 |  | 45.2 | 1.5″ | [AT 2021adkr](https://www.wis-tns.org/object/2021adkr), [AT 2023wvg](https://www.wis-tns.org/object/2023wvg), [AT 2024aigb](https://www.wis-tns.org/object/2024aigb), [AT 2026akqc](https://www.wis-tns.org/object/2026akqc) | 6 |
| Gaia DR3 6281432246412503424 |  | 56.1 | 3.5″ | [AT 2016cii](https://www.wis-tns.org/object/2016cii), [AT 2021fdj](https://www.wis-tns.org/object/2021fdj), [AT 2022lzx](https://www.wis-tns.org/object/2022lzx), [AT 2023jjz](https://www.wis-tns.org/object/2023jjz), [AT 2024cxy](https://www.wis-tns.org/object/2024cxy) | 12 |
| Gaia DR3 777395029106166272 |  | 113.7 | 1.8″ | [AT 2020ddn](https://www.wis-tns.org/object/2020ddn), [AT 2022aelj](https://www.wis-tns.org/object/2022aelj), [AT 2023zxk](https://www.wis-tns.org/object/2023zxk) | 5 |

All of them, with the slower ones, are in [list.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/moving_stars/list.csv).

## How sure is it?

- **Place.** I took all 283,000 stars in Gaia DR3 that move faster than 0.12″ a year, wound each one to the day of the entry, and looked for entries within 2″. For stars faster than 0.5″ a year I find 97. The typical miss is 0.3″. When I shift the sky by 90″ I find 0. When I let the stars move the wrong way I find 3.
- **Brightness.** The "new light" is as bright as the star, over a range of 12 magnitudes. 86 of the 97 agree within 0.8 magnitudes:

![Brightness of the star and of the new light](brightness.png)

- **Three are different.** AT 2020fx, AT 2021cub and AT 2023rbs were 2 to 6 magnitudes brighter than the star. Those are probably real: small red stars do flare up like that. The register already calls AT 2020fx a variable star. They are not counted among the 94.
- **A few reddest ones** look up to 1.5 magnitudes fainter than I expect, because I estimate their red brightness from Gaia's colours and that gets rough there. The several entries of one star agree with each other. In a few others the star had moved only a little, so just part of its light counted as new.
- **Slower stars** (0.12 to 0.5″ a year) needed a closer look, because they stay near their old place. A second check with ZTF's own history of each star settled 72 such entries: 21 more are the star itself, 36 are fainter than the star and up to 2″ beside it, most likely the leftover that remains when a star that has moved is subtracted from its old picture, 11 are real flares, and 4 stay undecided. All are in the list with that remark.
- **One of them has a type, and it is wrong:** [AT 2025kwj](https://www.wis-tns.org/object/2025kwj) stands in the register as a cataclysmic variable, a star that erupts. It is 0.13″ from a known, quiet white dwarf that moves 0.38″ a year, as bright as always (15.9 against 15.7 in red light). The old picture was from 2016; by 2025 the star had moved 3.6″.

Who sent them in: ZTF 54, MASTER 18, Pan-STARRS 11, ATLAS 5, others 6. This is not meant as blame. It takes a list of fast stars, wound to the right day, to see it.

**My own lists** went through the same check: none of the roughly 2,000 candidates on the other pages sits on a fast star.

## The same mistake elsewhere

The second check also wound the fast stars to the dates of other public lists. A few examples (all in [other_catalogues.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/moving_stars/other_catalogues.csv)):

- **Quasars that are neighbours.** 12 X-ray or radio sources in the quasar list Milliquas 7.2 are nearby red dwarfs that have since moved up to 30″ away, among them UV Ceti (9 light-years) and EQ Pegasi (20 light-years). The list gave them a 62 to 95 % chance of being a quasar. Version 8 has already dropped them.
- **A dwarf nova that is not one.** AT 2021kzb, one of the 94 above, went on into the variable-star index VSX as an erupting star ("UG"). It is an ordinary star that moves 2.2″ a year.
- **A star at 190,000 light-years that is at 500.** PS1 J133459.2+484310 is in the Pan-STARRS list of RR Lyrae candidates (Sesar and others 2017) with a score of 0.77 out of 1. Gaia measures its distance directly: about 150 parsecs. It is a cool white dwarf. Halo studies that use the list with a loose cut should drop it, and four more with low scores.
- **Two "supernova" candidates** of the Catalina survey (MLS160603:130317+260315, MLS160706:011517+313005) are stars passing by.
- **11 stars in the ATLAS list of variables** have long "periods" (5 to 400 days) that may only be the star slowly walking out of the measuring spot. Not proven, but worth a check before anyone uses those periods.

## Check your own

[check.py](check.py) tells you whether a fast star was at your place on your day. It needs only Python and the file [fast_stars.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/moving_stars/fast_stars.csv) (4,746 stars).

```
python check.py 164.0938 6.9961 2024-10-10
```

## Has this been done before?

That moving stars fool this kind of search is well known, see for example [Springer and others 2024](https://arxiv.org/abs/2403.09771), who built a method to tell moving from changing. I did not find a list of the ones in the register (search of 26 December 2026). The page of a single entry may carry a remark that I have not seen. If you know of an earlier list, please open an issue and I will credit it.

*Register: state of 26 December 2026. Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang; second check of the slow stars and the other catalogues by Gemini, an AI model made by Google. Not peer reviewed. This work has made use of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Also ZTF through the ALeRCE broker, Pan-STARRS1, the Fifth Catalogue of Nearby Stars (CNS5), the LHS catalogue, the 10 parsec sample.*
