# 211 probable supernovae that Gaia recorded and nobody announced one by one, as far as I could find

A supernova is the explosion of a whole star, bright enough to see from other galaxies. ESA's Gaia satellite passed over every spot of the sky about once a month, and it caught these by accident between 2014 and 2019: a new point of light on a galaxy, which then faded over weeks or months and was gone.

There are two lists. 123 events sit on the larger galaxies of the 2MASS catalogue (S1 to S127, S216 and S217), and 88 on smaller or fainter galaxies (S128 to S215).

**[Both lists, with places and dates](LIST.md)** · as table files: [large galaxies](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/list.csv), [small galaxies](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/small_galaxies.csv), [photos by a second telescope](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/chance_photos.csv) · every single visit: [large](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/light_curves.csv), [small](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/small_galaxies_light_curves.csv)

First 47 events: 25 December 2026, early morning. The rest were added later the same day, after every candidate had been compared with the full public list of the Transient Name Server (the official register, 217,852 objects, its file of 25 December 2026, 00:00 UT) and with everything reported there up to 13:00 that day (New York time), except the hour from 00:00 to 01:00 UT, whose file was not available.

**New, 28 December 2026: [what exploded, and how far away](types.md).** 42 of the 211 now have a type and a distance, from the coarse spectra Gaia took in passing. In an exam with a rule fixed before, 149 of 153 types and all 153 distances were right. The same program then sorted [278 explosions found by others](register_types.md).

<!-- register -->
**182 of the 211 have official names now** (state: 29 December 2026, 11:00 UT). Brandon Lang reported 170 of them to the Transient Name Server on 28 December 2026. 12 were registered first by Noel McDermott, on 26 and 28 December, after this list went out ([AstroNote 2026-409](https://www.wis-tns.org/astronotes/astronote/2026-409)). The official discovery credit for those is McDermott's: S12 is AT 2015kr, S64 is AT 2015kt, S66 is AT 2018mya, S67 is AT 2015ku, S97 is AT 2015kx, S117 is AT 2015kv, S131 is AT 2018mzn, S134 is AT 2015kw, S141 is AT 2015ks, S176 is AT 2015ky, S180 is AT 2017klw, S186 is AT 2015kz. The other 28 have no entry yet, mostly because something about them is in doubt (an active galaxy core close by, or a weak light curve). The columns `register_name` and `registered_by` in the lists say which is which.
<!-- /register -->

**Corrected the same day.** Six numbers of the first list are gone. A second, separate check searched 11 more lists and broke them, or left too much doubt:

| Taken out | Why |
|---|---|
| S37 | It is a known supernova: PSN J08232660-0454545 in NGC 2585, reported in November 2015 by Newton and Puckett. The position printed at the time is 12″ off, so my first search missed it. My mistake. |
| S41 | The ZTF survey sent out a public alert, ZTF19aadauen, on 11 January 2019, ten days before Gaia's first visit. Never registered. |
| S88 | ZTF sent out 49 public alerts, ZTF18abvueau, from September to December 2018, with the shape of a type Ia supernova. Never registered. |
| S116, S122, S126 | Faint, near the core, and their blue and red light rose too little for a new point of light. Not disproved, but too doubtful for this list. |

## Caught twice: 56 of them are on photos from Chile

The strongest check I could think of: did any other telescope happen to look at the same spot at the right time? The Dark Energy Camera in Chile photographed large parts of the southern sky in those years, for other reasons, and its archive is public. For every event I looked for photos taken while Gaia saw it, subtracted a photo of the same spot from another year, and measured what was left.

**56 events show a new point of light, on 59 photos**: S2, S6, S10, S33, S34, S39, S58, S59, S60, S70, S71, S73, S78, S84, S106, S107, S117, S121, S130, S131, S134, S137, S138, S146, S147, S148, S149, S150, S151, S157, S158, S166, S167, S168, S171, S172, S173, S175, S180, S183, S184, S185, S187, S189, S194, S195, S201, S203, S204, S205, S206, S207, S210, S211, S213 and S217. It sits 0.11″ from Gaia's place in the middle case and 0.25″ at most. So these are real new lights in the sky, seen by two telescopes, and not a fault in Gaia's data.

![photos of the events](chance_photos.jpg)

Each row of three: during the event, another year, the difference. Pictures are 21″ wide.

- **Photos from before.** For S33, S52, S102, S132, S191, S192 and S200 there is a photo from before the explosion, and the point is not there yet. The shortest gap: S200, 12 days before Gaia first saw it.
- **Not clear:** S17 (2015-08-18, in a long gap between two Gaia visits); S31 (2017-06-19, before Gaia saw it); S54 (2016-12-31, Gaia had it at G 20.1); S77 (2015-09-12, Gaia had it at G 22.2); S81 (2016-08-28, in a long gap between two Gaia visits); S96 (2016-06-07, Gaia had it at G 21.1); S144 (2016-08-26, Gaia had it at G 21.2); S159 (2018-07-17, Gaia had it at G 20.4); S169 (2015-11-05, Gaia had it at G 21.7); S181 (2016-09-25, Gaia had it at G 21.7); S192 (2016-02-06, Gaia had it at G 21.6); S198 (2015-11-08, in a long gap between two Gaia visits). There the bright core of the galaxy does not subtract cleanly, or the light was already very faint.
- **How often this fools itself:** the same steps with two photos that were both taken outside the event gave 0 false points in 32 tries.

A point counts as seen when it stands out by more than 8 times the noise, lies within 0.5″ of Gaia's place in both directions, at least 8 stars line the two photos up, and there is no dark spot right beside it (that would mean the core moved or blurred between the two photos). S2 and S59 are judged by eye: the point is plain to see, but only 6 and 7 stars line their photos up. All measurements: [chance_photos.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/chance_photos.csv).

## Missing light: 6 explosions frozen into a master picture

The ZTF survey in California finds new lights by subtracting a master picture of the sky, and it took many of those master pictures in 2018. If a star was exploding just then, its light got into the master picture. Ever since, the survey sees a hole at that spot: light that should be there and is not.

S60, S168, S206, S209, S216 and S217 have such a hole. Every one of the 2,950 detections ZTF made there is negative, spread over years, within 0.2″ of Gaia's place, and the master picture itself shows the extra point when later pictures are subtracted. So a second telescope recorded these too. I found no mention of these events anywhere. That supernovae can end up in ZTF's master pictures was known before: the ZTF team ([2021](https://arxiv.org/abs/2110.07256)), the SNAD team ([2021](https://arxiv.org/abs/2111.11555)) and the Fink team ([2026](https://arxiv.org/abs/2603.29511)) describe it. A search of the whole survey for such holes then gave [another list](../hidden_2018/README.md).

![light frozen into the master pictures](frozen_light.jpg)

- **Likely, but not clean: S44.** 66 of 67 detections are negative, but the bright core of its galaxy does not subtract cleanly, so the picture proves nothing.
- **Does chance do this?** 8 events north of -30° were brightest between November 2017 and November 2018, when master pictures were being made; 4 have a clear hole. Of the 99 others that ZTF can see, none has one. (S216 and S217 are left out of this count, because the hole is how they got in.)
- **Two got in this way: S216 and S217.** I had put them aside as too faint to be sure. Then I ran the same test on 19 such leftovers from those months, and three have a clear hole; of 20 leftovers from earlier years, none has. Two of the three sit on a galaxy and are now in the list. The third (Gaia DR4 2456989784605136512) is a lone blue point that was there before, with no galaxy to be seen: it may be a flaring star or a quasar, so it stays out.
- **Not counted: S173.** It has 10 negative detections, but all within a few days of October 2024, and its master picture shows no extra light.

Numbers: [frozen_light.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/frozen_light.csv).


## The special one: S190 hardly faded for a year

![light curve of S190](slow/slow.png)

Most supernovae are gone after a few months. S190 lost only half a magnitude in its first 356 days in Gaia's data and was followed for 634 days. The WISE satellite then saw it glow in the infrared. It has [its own page](slow/README.md), with what is known and what is not.

**New, 28 December 2026: [two more that took their time](slow/S213_S166.md).** S213 was photographed from Chile while it was **still getting brighter**, shone for a year, and dust around it glowed in the infrared until 2019.

![S213 before, rising, and after a year](slow/S213.png)

## What the surveys missed: the bright middles of galaxies

This is the useful part. Around the same large galaxies Gaia recorded two kinds of explosions: 870 that some survey had announced at the time, and 108 that nobody had. (Both brighter than magnitude 19.) They are not in the same places.

| Brightness (Gaia G) | Missed, within 2.5″ of the galaxy's centre | Missed, farther out |
|---|---|---|
| brighter than 16.5 | 1 of 12 (8 %) | 0 of 159 (0 %) |
| 16.5 to 17.5 | 12 of 32 (38 %) | 10 of 224 (4 %) |
| 17.5 to 18.3 | 13 of 48 (27 %) | 31 of 295 (11 %) |
| 18.3 to 19.0 | 14 of 31 (45 %) | 27 of 177 (15 %) |

So of the explosions of the same brightness, a clearly larger share went unnoticed when they sat close to the glaring core of their galaxy. Comparing galaxies of the same size and brightness, an event near the core was about 5.0 times as likely (in odds; 95 % range 3.0 to 8.2) to be missed. With only the missed events that pass the strictest test below, the number is 3.0 (1.6 to 5.5).

That surveys lose supernovae in galaxy centres has been known for decades and is usually handled with an estimate. What is new here, as far as I know, is counting them directly, with a telescope in space that does not care much about the glare. It matters because rates of supernovae, and of stars torn apart by black holes, are worked out from what the surveys found.

Limits of this number: the missed ones had to pass my rules and the known ones did not. I checked that the rules do not favour the middle: of 60 known explosions near a core, 40 pass (67 %), and of 13 known ones farther out, 11 pass (85 %). Some of the missed ones near a core could be flares of the core itself and not supernovae. And 2014 to 2016, when most of these happened, was before the big modern surveys ZTF and ATLAS were fully running.

## The pictures

### Large galaxies

![events, sheet 1](sheet_1.jpg)
![events, sheet 2](sheet_2.jpg)
![events, sheet 3](sheet_3.jpg)
![events, sheet 4](sheet_4.jpg)
![events, sheet 5](sheet_5.jpg)
![events, sheet 6](sheet_6.jpg)
![events, sheet 7](sheet_7.jpg)
![events, sheet 8](sheet_8.jpg)

### Small galaxies

![small galaxies, sheet 1](small_1.jpg)
![small galaxies, sheet 2](small_2.jpg)
![small galaxies, sheet 3](small_3.jpg)
![small galaxies, sheet 4](small_4.jpg)
![small galaxies, sheet 5](small_5.jpg)
![small galaxies, sheet 6](small_6.jpg)

Red circles mark the place. Pictures are 79″ wide, from surveys taken at other times, so the explosion itself is usually not in them.

## How they were found

1. All stars and star-like points in Gaia DR4's variability table that changed by more than 1.5 magnitudes, smoothly, and were seen for less than 800 days.
2. Kept only those on or right beside one of the 1.65 million galaxies of the 2MASS extended source catalogue.
3. The brightness curve must go up at most once and then fade by at least 1.4 magnitudes, with no comeback above 0.5. S4 and S6 miss that last mark late in their fade, when the light of the galaxy takes over, and were kept by hand. S5 and S14 came from an earlier search for bigger changes. S216 and S217 had failed the brightness limit of the two-colour test and came back because of their missing light.
4. Left out everything within 10″ of an entry in the Open Supernova Catalog, the lists of D. Bishop (Rochester Astronomy, 2013 to 2020) and the Gaia Science Alerts.
5. Compared with the Transient Name Server as described above. 16 have a *different* event nearby, from another time: S1 (SN 2008fj in the same galaxy); S10 (AT 2026imo, 10 arcsec away, a 2026 event); S13 (SN 2026abyk, 19 arcsec away, a 2026 event); S17 (AT 2021wki, 28 arcsec away, 2021); S21 (AT 2022py, 13 arcsec away, a 2022 event); S32 (SN 2014O, 16 arcsec away, a February 2014 event); S43 (SN 2026bsa, 4 arcsec away, 2026); S55 (AT 2017ym, 18 arcsec away, 2017); S74 (AT 2024eyt, 3 arcsec away, 2024); S84 (SN 2023rai, 15 arcsec away, 2023); S95 (AT 2022cwg, 6 arcsec away, 2022); S100 (AT 2025smc, 2 arcsec away, 2025); S104 (SN 2020axk, 19 arcsec away, 2020; AT 2024dtt, 22 arcsec away, 2024); S109 (AT 2021adse, 8 arcsec away, 2021); S119 (SN 2026omv, 9 arcsec away, 2026); S127 (SN 2023bg, 13 arcsec away, 2023).
6. Looked at each one by eye, with its picture and its curve.

## How I tried to break them

- **Backwards in time.** Explosions rise fast and fade slowly. Running the same rule on time-reversed curves finds far fewer: 177 pass forwards and 32 backwards. The backwards ones are mostly star clusters, variable stars and faint flicker of galaxy cores with peaks fainter than magnitude 19. That is why fainter events now need to pass the next test.
- **Two colours at once.** Gaia has a second instrument that measures blue and red light on their own. If a real point of light fades, both must lose the matching amount. 82 pass clearly, 25 are too noisy to say, 12 have too few points, and four were added later without this test (the table shows which). The ones that failed are not in the list. Known supernovae and the ones here give the same typical value, 1.31.
- **More lists.** The second check compared all but S4, S5, S6, S14, S216 and S217 with the transient lists of CBAT, MASTER, OGLE, ASAS-SN, the ZTF Bright Transient Survey, ZTF's single alerts (north of -31°) and three lists of galaxy core flares. What it hit is in the table at the top. Later the lists of the Catalina survey and of the SNAD team were added for all 211: nothing. Not searched, or not reachable: the Astronomer's Telegrams and the own tables of PTF and the Pan-STARRS survey.
- **Known variable stars and active galaxies.** All 211 were compared with the VSX catalogue of variable stars and the Milliquas catalogue of active galaxies, within 5″. VSX has only S205 (see below). SIMBAD was asked too, within 3″: it has no star and no supernova at any of them. Several sit on galaxies with an active core, see "What is not proven".
- **An older star at the spot.** Pan-STARRS pictures north of -30° were searched for a star that had always been there. Three candidates fell out.
- **Glow in the infrared.** Explosions in dusty places can heat the dust, which then glows for years. Of the 54 galaxies that the NEOWISE satellite measured well enough, 5 got brighter in both infrared colours in the two years after the explosion: S34, S49, S73, S89 and S101. The same test at three made-up dates per galaxy gave 0 hits in 163 tries. In S89 the infrared was already bright and fading before Gaia saw the flash, so there something started earlier. The other four rise after it, stay up for two to three years and go back down. That is what a supernova running into thick gas and dust does, and also what a star torn apart by a black hole does; S101 is 5.6″ from its galaxy's centre, which speaks for the supernova there.

**Gaia already had a hunch about many of them.** Gaia DR4 comes with the results of an automatic classifier, a program that sorts all variable sources. It gives 64 of these 123 the label "SN"; the other 59 have no label. None is labelled as anything else. An older version of that classifier already gave 55 of them the label "SN" in Gaia DR3, public since June 2022. So for those the kind of object has been in a public table for up to four years, as one line among millions, without a report, a name or a galaxy. What is added here is the check of each one, its galaxy, and the comparison with what was announced. The labels are in the columns `gaia_automatic_label` and `gaia_dr3_label_2022` of [list.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/list.csv).

## The four looked at hardest

A separate check tried to break these four, with spectra and older pictures, and did not manage to.

- **S14**, a type II supernova (from a massive star; broad hydrogen in Gaia's spectra), with a curve like the common II-P kind: bright for about 95 days, then a sudden drop. It sits on a spiral arm of ESO 216-G 036.
- **S6**, in a spiral arm of CGCG 045-094 (redshift 0.0232). It could still be seen 18 months later and got brighter once on the way, which points to an explosion running into gas around the star (possibly type IIn).
- **S5**, near WKK 2131. Strong calcium, no strong hydrogen. Type not known.
- **S19**, 1.6″ from the centre of CGCG 300-078 (redshift 0.0284). The centre of the galaxy is a separate Gaia source that stayed steady, so it is not the galaxy flickering. Type not known, possibly Ia.

## The small galaxies

The same search, away from the 2MASS galaxies. Here most candidates turn out to be glare beside a bright star or flaring stars of our own galaxy.

**With Gaia's label "SN"** (S128 to S189): 99 passed the same rules. Out went:

- 5 that the MASTER telescopes had announced at the time, as probable dwarf novae (flaring stars of our galaxy). The official register does not have them, MASTER's own list does.
- 11 with a star-like point at the spot, probably also flaring stars.
- 1 that Noel McDermott registered a few hours before this list went out (AT 2015kq).
- 20 where the galaxy is too faint to be sure of, or no galaxy can be seen.

That leaves 62. 31 of them had the "SN" label already in 2022. The older classifier called S158 an active galaxy core instead, with a very low score (0.17); the photo from Chile shows the new light beside the core.

**Without a label** (S190 to S215): Gaia DR4's classifier says nothing about these, so they had to pass the two-colour test clearly. (The older DR3 classifier did call S193, S196 and S199 "SN" in 2022.) 41 did. Out went 6 with a star-like point at the spot and 9 where the galaxy is too faint or the picture leaves doubt. That leaves 26. Without the label they are a little less certain as a group, but 9 of them are confirmed by a second telescope (photos from Chile or missing light, see above).

That makes 88, each on a galaxy one can see in the picture. They were compared with the same lists as the others (register, Open Supernova Catalog, CBAT, MASTER, OGLE, ZTF alerts north of -30°).

**One to be careful with: S205.** Gaia's older classifier (DR3, 2022) took it for a cataclysmic variable, a flaring star of our own galaxy, though with a low score (0.58), and the VSX catalogue of variable stars copied that. The photo from Chile shows the new light beside the middle of a small stretched galaxy, which speaks for a supernova. It is not settled.

 The separate checker that went through the first list has not gone through this one, except for S190.

65 of the 88 lie within 2.5″ of the middle of their galaxy, or have no measured distance from it. There a flare of the core is possible too.

## Correction of the brightnesses

28 December 2026: every Gaia G brightness I had given for these 211 events was 0.06 magnitudes too faint (about 6% in light). I had turned Gaia's counts into magnitudes with the zero point of its third release, 25.6874. The fourth release uses 25.6237, as [one of its own papers](https://arxiv.org/abs/2612.03531) says and as Gaia's own magnitudes in the light curve files show. The tables here and [the list](LIST.md) are corrected (good to 0.01). Older pictures and pages, and the 170 reports in the official register, still carry the fainter numbers. Places, dates, types and distances are not affected.

## What is not proven

- No proper spectrum exists of any of them, as far as I know. So they stay *probable*.
- These 40 lie within 16° of the plane of the Milky Way: S3, S5, S8, S9, S13, S14, S18, S22, S24, S26, S29, S32, S35, S36, S40, S42, S46, S48, S49, S50, S51, S53, S61, S63, S65, S72, S74, S76, S79, S83, S85, S86, S91, S94, S105, S108, S114, S120, S127 and S216. A nova or a dwarf nova of our own galaxy that happens to sit in front of a distant one is not excluded there.
- These 39 lie within 2.5″ of the centre of their galaxy: S1, S4, S7, S11, S16, S19, S20, S23, S25, S28, S29, S30, S31, S34, S38, S43, S44, S45, S46, S47, S60, S66, S70, S71, S73, S77, S82, S86, S87, S89, S90, S95, S96, S103, S106, S110, S113, S114 and S124. There a star torn apart by a black hole, or a flare of the core, is also possible.
- Seven are on galaxies whose core is known to be active, so it can flare by itself: S96 (0.2″ from the core), S11 (1.3″), S103 (1.9″), S30 (2.2″), S2 (3.4″), S217 (4.6″) and S33 (4.6″). S96 is the weakest: it is right on the core and was seen for 21 months. SIMBAD adds S144 (0.8″), S45 (1.3″), S43 (1.5″) and S25 (2.5″, only weakly active), and calls the cores of S113, S46 and S48 possibly active. (These distances are from the place of the core given in those lists. The tables measure from the centre of the galaxy in the pictures, so they can differ by a few tenths.)
- S50 may not be in a galaxy at all. The ESO catalogue put a question mark behind its "galaxy", and SIMBAD lists that as a possible planetary nebula of our own Milky Way.
- S23, S34 and S49 lasted more than a year at or near the centre of their galaxy. They may be long-lived supernovae or stars torn apart by a black hole; the data here cannot tell which.
- Survey teams may have seen some of these and never made it public. The Transient Name Server only started in 2016.
- Three have a later event almost at the same spot: S100 (AT 2025smc, 2″), S74 (AT 2024eyt, 3″) and S43 (SN 2026bsa, 4″). Two explosions in one galaxy are common, but at 2″ or 3″ it could also be one source that flares again.

## Who else

This is a race, and others are in it. In the 40 days up to 25 December 2026 people registered 385 events from before 2021 at the Transient Name Server, 260 of them by Deepnil Ray and 70 by Phuong Cao; Noel McDermott ([AstroNote 2026-378](https://www.wis-tns.org/astronotes/astronote/2026-378)), Simonluca Landi, Ashar Ahmed Fazal, William Snell, Rory Bourdon and others registered more. Everything they had registered by the time given above is left out here. Majumdar, Wyrzykowski and Gromadzki ([arXiv 2612.10806](https://arxiv.org/abs/2612.10806)) published 21 flares of galaxy cores from the same data; none is in this list.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
