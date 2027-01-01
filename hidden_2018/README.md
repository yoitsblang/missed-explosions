# 231 probable supernovae hidden in the survey's own master pictures

In 2018 the Zwicky Transient Facility (ZTF) in California started to photograph the northern sky every few nights. It finds exploding stars by comparing each new photo with a *master picture* of the same spot, built from photos of the first months. If a star was exploding just then, its light went into the master. From that day on, the survey sees the opposite of an explosion: light that is *missing*, night after night, for years.

This is a list of 231 such places. In each one the light went missing for good, something shone there while the master was made and then faded, and it sits on a galaxy. None is in the official register of new stars (Transient Name Server) or in the other lists named below. The first 95 (H1 to H95) were published here on 25 December 2026. The other 136 came out of a second round, which also looked at the middles of galaxies and at fainter ones.

<!-- register -->
**80 of the 231 have official names now** (state: 29 December 2026, 11:00 UT). Brandon Lang reported them to the Transient Name Server on 28 December 2026: the ones with a sharp dot on the photos and enough good nights. See the column `register_name` in [list.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_2018/list.csv).
<!-- /register -->

![Six examples](examples.jpg)

*Left: the master picture, with the explosion in it. Second: the middle value of later photos of the same field. Third: the galaxy. Right: the brightness in the public ZTF data. The marks point at the spot. In the colour picture of H36 a green dot sits on the spot, so that other telescope may have caught it too.*

## Two at once: H26

![H26 and Gaia18bjh](two_at_once.jpg)

On 29 May 2018 the Gaia satellite's alert team reported a new star, Gaia18bjh (AT 2018ceo), in the outskirts of the giant galaxy LEDA 163364. The same ZTF master picture holds a second and stronger one, 11″ away: H26. It was still brightening when Gaia18bjh was already fading, and was brightest around 9 June 2018. So two probable supernovae shone in one galaxy at the same time, or at least in the same direction, and I found only one of them in the lists.

## How they were found

1. The ALeRCE broker keeps all public ZTF alerts. I asked it for every object that *began* as missing light, stayed for more than 500 days and never changed much: about 540,000, most of them stars in the Milky Way or errors.
2. Of these I kept the places away from the Milky Way whose nearest Pan-STARRS source is a galaxy, up to 12″ from its centre (six belong to larger galaxies and sit 13″ to 19″ out: H16, H20, H44, H88, H112 and H141), with at least 10 detections over more than a year against one master, of which 97 % or more are negative.
3. There had to be a second sign that something shone there at the right time. Either the source fades in the public light curves (146 of the 231), or it was brighter in 2018 by just as much light as is missing now (56), or the Gaia satellite saw a short-lived source at the spot (29).
4. Anything within 10″ of a known event of that time was taken out, and so were known active galaxies, galaxies with the infrared colour of an active core, and known flaring stars.
5. **The photo test.** I took ZTF photos from the time when it was brightest and subtracted photos taken a year or more later. If a star exploded there, one sharp dot is left. Every one of the 136 new ones had to show it.
6. I looked at every light curve, galaxy and difference. 179 places with a doubt are in [less_certain.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_2018/less_certain.csv) and are not counted. Among them are a few that kept shining for more than a year or lit up again later.

## Why I think they are supernovae

- **The photos show them.** 222 of the 231 leave a sharp dot. Of the first 95, 86 do. For 6 the dot is weak (H38, H57, H75, H84, H85, H94) and for 3 the difference is not clean (H48, H61, H69), so these nine are less sure than the others. The same test shows a dot for 173 of 205 known events.
- **Another telescope saw 41 of them.** The Gaia satellite has a source within 0.25″ that was there only for a short time around the right date. These are independent of ZTF: H22, H24, H25, H27, H98, H99, H105, H109, H111, H117, H118, H120, H121, H122, H125, H133, H136, H142, H144, H154, H157, H158, H159, H160, H161, H164, H167, H169, H171, H174, H178, H183, H189, H198, H201, H206, H213, H226, H227, H228, H231.
- **The same search finds the known ones.** 213 places passed the same tests and are already in the lists. 69 of them have a type from a spectrum or a similar judgement: 68 are supernovae and the other one is an ILRT, a rarer and fainter kind of outburst. None is a flaring star or an active galaxy core.
- **Ordinary sources do not pass.** I put 149 ordinary sources of similar brightness near these places through the fading test. None passed.
- **They are as bright as supernovae.** For 189 the distance of the galaxy is known or can be estimated from its colours. The true brightness is −18.9 in the middle, and half of them lie at −19.5 to −18.1. Most of these distances are estimates (only 22 are measured), so single values can be well off. Where the value was far too bright for any supernova I left it out of the table: there the distance must be wrong, or the event is something else. The distance is probably also wrong for H88 (−21.6) and for the three faintest, H30 (−15.6), H185 (−15.1) and H112 (−14.6).
- **They came and went once.** The light curves run to 2025. I left out the places that lit up again.

## What is not proven

- There is no spectrum of any of them, and now nobody can take one. They stay *probable*.
- **The middles of galaxies are less certain.** 66 of the 136 new ones, and H2, H35 and H37 of the first 95, are less than 0.7″ from the centre of their galaxy. There a star torn apart by the central black hole, or a flare of the core, is also possible. Seven known events so close to a centre passed the same tests and have a type, and all seven are supernovae. But seven is a small number, and the share of such places is larger in my list than among the known ones.
- H97, H113, H132, H138, H140, H166 stand in the International Variable Star Index as slowly pulsating stars, from the same computer-made list as the [82 filed as stars](../filed_as_stars/README.md). They flared once and have been still since, so I think that entry is wrong.
- "Not in the lists" means: Transient Name Server (full public list of 26 December 2026, 0:00 UT), Open Supernova Catalog, the SNAD catalogue, the Catalina survey's lists, MASTER, the ZTF Bright Transient Survey, the ZTF team's two public type Ia samples, the catalogue of 12,993 ZTF light curves by Garretson and others (2021) and the CBAT list. The ZTF team may well have some of them in its own files.
- Three galaxies had another, unrelated event years earlier or later: H110 (PTF10jdw, 2010, 6.0″ away), H115 (AT 2025scb, 2.9″) and H190 (AT 2026vtk, 4.6″).
- Do not count them twice: H22 is also in my [Gaia list](../supernovae/README.md) as S216, and 11 of the first 95 are also in the list of supernovae [filed as stars](../filed_as_stars/README.md) (H6, H13, H18, H23, H29, H30, H31, H32, H41, H46, H54). The second round found 13 more of that list again. Those are not counted here.
- A few could be other rare outbursts, or flaring stars of our own galaxy that happen to lie in front of another one.
- The survey's masters only caught what was bright in the first months, so this list says little about how many supernovae were missed in all.

## What was known before

That supernovae can sit in ZTF's masters is not my discovery. The ZTF team dealt with it for its type Ia sample ([Dhawan and others 2021](https://arxiv.org/abs/2110.07256)), and the Fink team described the flat negative light curves it leaves behind ([2026](https://arxiv.org/abs/2603.29511)). The SNAD team found unreported supernovae of 2018 in the public ZTF light curves, and noted that for three of them the master held the explosion ([Aleo and others 2021](https://arxiv.org/abs/2111.11555)); events in their catalogue are left out here. I have not found an earlier search that starts from the missing light. If you know of one, or if one of these is on a list I did not check, please open an issue and I will credit it.

## The files

| File | What is in it |
|---|---|
| [list.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_2018/list.csv) | the 231 events with places, dates, brightness, galaxy, photo test, Gaia source |
| [light_curves.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_2018/light_curves.csv) | the public ZTF brightness measurements, 2018 to early 2020 |
| [less_certain.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_2018/less_certain.csv) | 179 more that did not make the list, and why |

"Brightest seen" is the brightest moment in the public photos. The real peak may have been earlier. Brightness is that of the explosion alone, without its galaxy.

| Name | Place (J2000) | Brightest seen | Brightness | From the centre | True brightness | Photo test | Seen by Gaia | ZTF name |
|---|---|---|---|---|---|---|---|---|
| H1 | 16:55:09.11 -19:51:36.4 | 2018-06-20 | 18.31 (r) | 5.9″ |  | sharp dot |  | ZTF18abjyang |
| H2 | 16:01:59.32 +15:57:50.1 | 2018-04-10 | 17.7 (r) | 0.57″ | −19.8 | sharp dot |  | ZTF18abgugud |
| H3 | 22:39:59.72 +31:43:33.1 | 2018-05-25 | 18.71 (r) | 1.08″ | −19.3 | sharp dot |  | ZTF18abckpwp |
| H4 | 03:56:07.15 +34:32:37.3 | 2018-09-09 | 18.3 (r) | 10.8″ |  | sharp dot |  | ZTF18acaksrq |
| H5 | 15:28:03.24 +53:33:22.6 | 2018-03-21 | 19.03 (r) | 1.57″ | −18.0 | sharp dot |  | ZTF18aakuqee |
| H6 | 17:32:15.75 +27:03:51.2 | 2018-04-08 | 19.58 (r) | 1.86″ | −19.5 | sharp dot |  | ZTF18aamnquz |
| H7 | 16:31:11.40 +41:52:07.7 | 2018-04-03 | 18.58 (g) | 0.71″ | −19.5 | sharp dot |  | ZTF18aarusil |
| H8 | 14:50:56.49 +14:27:47.1 | 2018-04-10 | 19.51 (r) | 1.26″ | −19.7 | sharp dot |  | ZTF18aauwntn |
| H9 | 20:18:55.28 +07:51:09.2 | 2018-04-17 | 18.69 (r) | 4.0″ |  | sharp dot |  | ZTF18abfkpxw |
| H10 | 04:12:41.54 +36:27:21.4 | 2018-08-15 | 18.48 (r) | 8.9″ |  | sharp dot |  | ZTF18acsjioc |
| H11 | 05:07:28.24 +72:52:35.7 | 2018-08-18 | 18.76 (r) | 4.9″ |  | sharp dot |  | ZTF18abtmxqy |
| H12 | 08:41:44.04 +73:18:24.7 | 2018-04-11 | 18.13 (r) | 1.1″ | −19.6 | sharp dot |  | ZTF18acccaxn |
| H13 | 17:31:11.78 +65:08:14.2 | 2018-03-21 | 20.09 (r) | 1.17″ | −17.6 | sharp dot |  | ZTF18aaiywzk |
| H14 | 16:26:30.71 +31:30:33.8 | 2018-04-14 | 19.03 (r) | 4.75″ | −18.9 | sharp dot |  | ZTF18aajrduw |
| H15 | 17:37:11.61 +29:17:50.9 | 2018-04-08 | 19.26 (r) | 1.04″ | −19.5 | sharp dot |  | ZTF18aajazyz |
| H16 | 03:12:27.27 -27:08:11.9 | 2018-09-05 | 19.48 (g) | 15.54″ | −17.4 | sharp dot |  | ZTF18acbyybn |
| H17 | 22:43:40.66 +19:42:26.7 | 2018-06-08 | 19.83 (g) | 3.78″ | −16.2 | sharp dot |  | ZTF18abjgyan |
| H18 | 16:53:37.44 +37:26:44.1 | 2018-03-27 | 19.72 (g) | 2.07″ | −18.9 | sharp dot |  | ZTF18aagrhvc |
| H19 | 02:45:05.80 -06:05:44.3 | 2018-08-18 | 18.9 (r) | 5.5″ | −18.8 | sharp dot |  | ZTF18abvldqm |
| H20 | 13:54:19.54 +07:22:53.6 | 2018-04-10 | 18.98 (r) | 18.85″ | −18.7 | sharp dot |  | ZTF18abcedbj |
| H21 | 22:39:07.72 +27:54:11.3 | 2018-05-19 | 19.38 (r) | 1.3″ | −19.0 | sharp dot |  | ZTF18abtpgtg |
| H22 | 08:17:58.38 -09:15:28.7 | 2018-11-04 | 19.24 (g) | 4.4″ |  | sharp dot | yes | ZTF18aczdmte |
| H23 | 21:49:35.08 +19:38:21.4 | 2018-05-18 | 19.57 (r) | 1.55″ | −20.1 | sharp dot |  | ZTF18abascyv |
| H24 | 00:02:21.86 +22:56:10.1 | 2018-06-14 | 18.94 (r) | 2.09″ | −19.8 | sharp dot | yes | ZTF18abumbiw |
| H25 | 09:01:22.47 -16:43:56.3 | 2018-11-21 | 19.3 (r) | 7.3″ |  | sharp dot | yes | ZTF19aanwgbg |
| H26 | 21:45:55.81 -12:18:14.4 |  | 18.74 (g) | 6.71″ | −18.2 | sharp dot |  | ZTF18abvbdan |
| H27 | 23:24:18.05 +48:35:17.2 | 2018-06-12 | 19.12 (r) | 1.1″ |  | sharp dot | yes | ZTF18abvuast |
| H28 | 22:54:02.05 +30:05:47.1 | 2018-05-18 | 18.63 (r) | 1.87″ | −17.9 | sharp dot |  | ZTF18abcnnhg |
| H29 | 15:38:21.09 +38:01:01.4 | 2018-04-11 | 19.33 (r) | 2.74″ | −19.7 | sharp dot |  | ZTF18aamoklo |
| H30 | 12:26:03.77 +59:14:50.8 | 2018-04-11 | 20.04 (r) | 2.02″ | −15.6 | sharp dot |  | ZTF18aaqkvtt |
| H31 | 16:32:36.53 +52:18:49.3 | 2018-03-21 | 20.43 (r) | 4.27″ | −18.9 | sharp dot |  | ZTF18aaltxke |
| H32 | 11:32:44.52 +59:51:01.3 | 2018-04-11 | 19.8 (r) | 0.78″ | −20.5 | sharp dot |  | ZTF18aautlqr |
| H33 | 17:12:37.25 -05:56:40.3 |  | 18.56 (r) | 6.0″ |  | sharp dot |  | ZTF19aavtllz |
| H34 | 21:55:38.41 +32:47:59.3 | 2018-06-24 | 19.0 (r) | 5.5″ |  | sharp dot |  | ZTF18abmaqld |
| H35 | 10:13:32.94 +58:14:44.2 | 2018-03-28 | 19.56 (g) | 0.37″ | −18.0 | sharp dot |  | ZTF18acegdvh |
| H36 | 17:11:16.85 +61:13:27.7 | 2018-04-08 | 19.11 (r) | 5.06″ | −19.3 | sharp dot |  | ZTF18aasnyal |
| H37 | 15:48:56.65 +31:41:52.8 | 2018-03-21 | 20.07 (r) | 0.69″ | −20.1 | sharp dot |  | ZTF18aagrhzh |
| H38 | 21:36:36.61 +30:38:41.1 | 2018-05-11 | 19.09 (r) | 3.2″ |  | weak dot |  | ZTF18abrnvuw |
| H39 | 14:56:58.12 +36:36:33.1 | 2018-04-02 | 19.85 (g) | 0.84″ | −18.2 | sharp dot |  | ZTF18aaiabbi |
| H40 | 03:05:29.59 -07:35:56.5 | 2018-08-15 | 19.52 (r) | 6.63″ | −18.9 | sharp dot |  | ZTF18abvfvgp |
| H41 | 16:47:46.29 +46:58:57.3 | 2018-04-08 | 20.04 (r) | 6.63″ | −19.4 | sharp dot |  | ZTF18aarpvva |
| H42 | 22:31:35.44 -11:56:05.9 | 2018-06-13 | 18.63 (g) | 2.98″ | −19.1 | sharp dot |  | ZTF18acauooh |
| H43 | 04:53:23.29 -09:11:24.8 | 2018-09-10 | 19.36 (g) | 3.64″ | −18.4 | sharp dot |  | ZTF18adbdnys |
| H44 | 05:15:39.34 -13:27:24.8 | 2018-09-07 | 19.23 (r) | 12.94″ | −17.4 | sharp dot |  | ZTF19aabmfst |
| H45 | 10:29:26.17 +56:14:05.3 | 2018-04-11 | 19.59 (r) | 7.45″ | −19.1 | sharp dot |  | ZTF18aazwuqy |
| H46 | 14:55:17.82 +59:29:07.5 | 2018-04-23 | 19.86 (r) | 1.34″ | −19.0 | sharp dot |  | ZTF18aajpolm |
| H47 | 23:27:16.15 +32:01:24.9 | 2018-06-13 | 18.99 (r) | 3.8″ | −18.6 | sharp dot |  | ZTF18abvzkvu |
| H48 | 23:58:33.91 +47:23:46.7 | 2018-06-02 | 19.46 (r) | 3.3″ |  | not clean |  | ZTF18abgtfyd |
| H49 | 23:34:43.64 +28:39:48.4 | 2018-06-25 | 19.88 (r) | 1.9″ | −19.3 | sharp dot |  | ZTF18acxgnsa |
| H50 | 17:46:48.76 +25:49:12.8 | 2018-04-11 | 19.91 (r) | 3.76″ | −19.2 | sharp dot |  | ZTF18aapcpez |
| H51 | 14:39:49.80 +10:08:42.5 | 2018-04-10 | 19.2 (r) | 2.6″ | −17.6 | sharp dot |  | ZTF19aaomlqm |
| H52 | 04:08:46.58 +02:56:47.9 | 2018-08-27 | 19.05 (r) | 4.02″ | −18.7 | sharp dot |  | ZTF19abyemgl |
| H53 | 19:41:20.96 +64:22:15.6 | 2018-05-06 | 20.31 (g) | 0.74″ | −20.2 | sharp dot |  | ZTF18abapima |
| H54 | 17:13:11.19 +25:55:47.4 | 2018-04-14 | 19.87 (r) | 10.09″ | −17.1 | sharp dot |  | ZTF18aaylrcw |
| H55 | 18:34:16.98 +65:20:57.7 | 2018-04-27 | 21.34 (g) | 0.72″ | −19.9 | sharp dot |  | ZTF18aaudrfj |
| H56 | 00:47:00.73 -03:41:46.5 | 2018-08-15 | 19.91 (r) | 3.5″ |  | sharp dot |  | ZTF18abxgfgk |
| H57 | 18:00:23.51 +55:35:00.1 | 2018-05-11 | 20.16 (r) | 1.27″ | −16.8 | weak dot |  | ZTF18aavlrqz |
| H58 | 15:13:54.84 +08:41:48.7 | 2018-04-14 | 19.86 (r) | 1.52″ | −20.9 | sharp dot |  | ZTF18aagrmtb |
| H59 | 18:38:37.70 +42:52:17.6 | 2018-03-21 | 19.7 (r) | 3.09″ | −18.8 | sharp dot |  | ZTF18aasllkh |
| H60 | 01:27:14.28 -05:01:23.5 | 2018-08-23 | 19.92 (r) | 1.66″ | −19.3 | sharp dot |  | ZTF18abtzieg |
| H61 | 03:57:34.74 +25:18:39.9 | 2018-11-07 | 19.29 (r) | 0.8″ |  | not clean |  | ZTF19abutbrq |
| H62 | 00:42:06.81 +37:07:24.0 | 2018-06-05 | 19.7 (r) | 6.0″ |  | sharp dot |  | ZTF18abmonjs |
| H63 | 00:51:08.34 +32:46:31.1 | 2018-06-25 | 19.2 (r) | 4.68″ | −19.8 | sharp dot |  | ZTF18abvkpxn |
| H64 | 16:24:29.75 +64:42:04.9 | 2018-03-26 | 21.0 (g) | 1.37″ | −19.8 | sharp dot |  | ZTF18aasbkcs |
| H65 | 18:33:19.29 +33:57:57.9 | 2018-04-14 | 20.65 (r) | 0.73″ | −18.8 | sharp dot |  | ZTF18aavkyrc |
| H66 | 13:15:41.44 +11:11:58.9 | 2018-04-09 | 20.07 (r) | 5.13″ | −19.2 | sharp dot |  | ZTF18acnolfa |
| H67 | 17:16:45.02 +42:08:50.8 | 2018-04-01 | 19.97 (g) | 2.6″ | −16.5 | sharp dot |  | ZTF18aainalt |
| H68 | 18:12:59.91 +33:29:37.4 | 2018-05-08 | 20.2 (r) | 5.61″ | −16.6 | sharp dot |  | ZTF18absmgsf |
| H69 | 17:18:58.18 +28:25:01.8 | 2018-03-27 | 20.7 (g) | 0.8″ |  | not clean |  | ZTF18aaogknn |
| H70 | 15:14:37.93 +37:33:39.0 | 2018-04-06 | 20.5 (r) | 0.92″ | −17.3 | sharp dot |  | ZTF18aalsxqd |
| H71 | 05:57:29.22 -10:37:51.3 | 2018-09-07 | 20.03 (r) | 1.1″ |  | sharp dot |  | ZTF20aagrwci |
| H72 | 15:11:04.89 +36:50:43.1 | 2018-03-21 | 20.5 (r) | 7.51″ | −19.7 | sharp dot |  | ZTF18aajzkey |
| H73 | 11:41:26.54 +61:15:17.8 | 2018-04-08 | 20.36 (r) | 4.14″ | −19.9 | sharp dot |  | ZTF18aatvysl |
| H74 | 02:45:08.65 +25:59:04.4 | 2018-09-08 | 19.56 (r) | 3.2″ |  | sharp dot |  | ZTF19aaintlg |
| H75 | 16:38:43.26 +36:59:13.2 | 2018-04-03 | 20.78 (g) | 1.33″ | −18.5 | weak dot |  | ZTF18aamotxr |
| H76 | 00:11:25.38 -03:54:50.5 | 2018-08-06 | 19.3 (r) | 4.74″ | −20.3 | sharp dot |  | ZTF19abehglu |
| H77 | 23:06:07.95 -03:05:27.2 | 2018-08-05 | 19.76 (r) | 0.76″ | −19.5 | sharp dot |  | ZTF19aayikkn |
| H78 | 16:20:03.94 +25:04:38.2 | 2018-03-21 | 20.8 (r) | 1.04″ | −17.9 | sharp dot |  | ZTF18aamfpfw |
| H79 | 22:07:26.87 -01:22:35.9 |  | 20.08 (r) | 1.87″ | −19.2 | sharp dot |  | ZTF19abctjrs |
| H80 | 18:49:12.28 +44:16:48.8 | 2018-03-27 | 20.22 (g) | 3.38″ | −18.9 | sharp dot |  | ZTF18aasnkwl |
| H81 | 03:06:20.63 +20:17:42.2 | 2018-08-10 | 19.43 (r) | 5.3″ |  | sharp dot |  | ZTF18acuizeh |
| H82 | 00:19:21.68 +44:12:37.7 | 2018-06-14 | 20.3 (r) | 6.5″ |  | sharp dot |  | ZTF18abvuesy |
| H83 | 16:25:20.59 +48:18:25.3 | 2018-04-11 | 20.97 (r) | 1.0″ | −20.3 | sharp dot |  | ZTF18aaymrhn |
| H84 | 17:27:05.04 +36:04:21.4 | 2018-04-03 | 20.8 (g) | 1.18″ | −19.2 | weak dot |  | ZTF18aaohqpt |
| H85 | 00:10:40.80 +21:39:55.5 | 2018-06-05 | 19.63 (r) | 1.75″ | −16.7 | weak dot |  | ZTF19abkdefs |
| H86 | 16:38:02.44 +60:28:02.8 | 2018-04-11 | 20.67 (r) | 0.84″ | −17.4 | sharp dot |  | ZTF18aaunuhg |
| H87 | 18:20:05.76 +35:49:48.1 | 2018-03-21 | 20.86 (r) | 1.96″ | −17.6 | sharp dot |  | ZTF18aaoktdu |
| H88 | 16:17:37.44 +41:26:50.6 | 2018-04-14 | 20.71 (r) | 12.8″ | −21.6 | sharp dot |  | ZTF18aayvjec |
| H89 | 18:58:34.49 +45:07:11.3 | 2018-04-03 | 20.13 (g) | 1.48″ | −18.3 | sharp dot |  | ZTF18aauejcn |
| H90 | 02:04:17.21 +41:10:21.4 | 2018-06-20 | 19.95 (g) | 1.8″ |  | sharp dot |  | ZTF19abxuvln |
| H91 | 16:59:32.26 +23:22:14.7 | 2018-04-02 | 20.87 (g) | 1.25″ | −19.8 | sharp dot |  | ZTF18aarpasu |
| H92 | 14:29:40.02 +32:39:09.9 | 2018-03-27 | 20.73 (g) | 2.87″ | −18.7 | sharp dot |  | ZTF18aaiaxnf |
| H93 | 16:31:27.87 +28:41:40.8 | 2018-03-21 | 21.08 (r) | 1.63″ | −17.7 | sharp dot |  | ZTF18aagrdrx |
| H94 | 17:09:30.35 +42:33:39.4 | 2018-03-30 | 21.11 (g) | 1.04″ | −18.9 | weak dot |  | ZTF18abagdyc |
| H95 | 19:16:39.58 +45:15:58.1 | 2018-03-27 | 20.29 (g) | 1.2″ |  | sharp dot |  | ZTF18aavulxl |
| H96 | 13:31:21.89 +62:13:30.4 | 2018-04-03 | 18.78 (g) | 0.23″ | −19.0 | sharp dot |  | ZTF18aakslgz |
| H97 | 15:06:50.63 +57:25:46.9 | 2018-04-03 | 18.31 (g) | 0.21″ | −19.4 | sharp dot |  | ZTF18aaktfwk |
| H98 | 09:24:37.31 -17:56:11.6 | 2018-04-18 | Gaia only | 0.16″ | −19.2 | sharp dot | yes | ZTF18accdvpr |
| H99 | 03:58:20.87 -05:45:16.5 | 2018-08-15 | Gaia only | 0.21″ | −18.8 | sharp dot | yes | ZTF18abtsumi |
| H100 | 18:06:35.86 +32:17:23.6 | 2018-03-27 | 18.84 (g) | 0.55″ | −18.1 | sharp dot |  | ZTF18aamieyf |
| H101 | 00:17:11.27 +25:16:48.3 | 2018-06-05 | 17.92 (r) | 0.17″ | −20.7 | sharp dot |  | ZTF18absoorm |
| H102 | 23:17:22.29 +24:28:00.2 | 2018-06-04 | 18.57 (r) | 0.42″ | −19.2 | sharp dot |  | ZTF18abcripd |
| H103 | 13:19:01.83 +43:15:15.9 | 2018-04-13 | 20.13 (r) | 0.75″ | −16.4 | sharp dot |  | ZTF18aagrekf |
| H104 | 00:52:12.16 -01:06:41.4 | 2018-08-21 | 19.4 (r) | 1.46″ | −17.1 | sharp dot |  | ZTF18abunncg |
| H105 | 08:44:39.37 -08:49:30.8 | 2018-11-01 | Gaia only | 0.03″ |  | sharp dot | yes | ZTF18acvwgku |
| H106 | 20:29:50.41 +10:52:22.5 | 2018-05-18 | 19.9 (r) | 4.8″ |  | sharp dot |  | ZTF18aczyfhy |
| H107 | 21:09:47.77 +06:20:23.9 | 2018-06-24 | 19.48 (r) | 0.95″ | −18.8 | sharp dot |  | ZTF18abwembb |
| H108 | 15:45:51.40 +27:44:07.3 | 2018-04-03 | 18.38 (g) | 0.2″ | −19.3 | sharp dot |  | ZTF18aaxmnpn |
| H109 | 08:14:26.90 -03:01:47.2 | 2018-04-10 | Gaia only | 0.06″ | −19.1 | sharp dot | yes | ZTF18acnntde |
| H110 | 15:42:00.29 +47:35:34.7 | 2018-03-21 | 19.78 (r) | 6.03″ | −18.3 | sharp dot |  | ZTF18aatbzry |
| H111 | 16:45:53.83 +60:42:22.9 | 2018-05-25 | Gaia only | 1.38″ | −15.9 | sharp dot | yes | ZTF18aasbjbq |
| H112 | 23:05:44.89 +28:41:48.6 | 2018-06-06 | 19.58 (r) | 15.32″ | −14.6 | sharp dot |  | ZTF18abvjyok |
| H113 | 17:26:28.24 +26:33:33.7 | 2018-03-28 | 19.33 (g) | 0.24″ | −18.9 | sharp dot |  | ZTF18aannyim |
| H114 | 07:58:34.02 -04:55:46.6 | 2018-11-01 | 19.65 (g) | 1.4″ |  | sharp dot |  | ZTF18acrxogk |
| H115 | 22:41:06.92 +26:50:39.5 | 2018-06-06 | 19.39 (g) | 3.18″ | −18.2 | sharp dot |  | ZTF18acavjcr |
| H116 | 16:37:52.79 +11:38:30.1 | 2018-04-14 | 19.77 (r) | 0.05″ | −19.2 | sharp dot |  | ZTF18aaylsqc |
| H117 | 01:37:11.45 -01:44:18.0 | 2018-08-15 | Gaia only | 0.2″ | −19.4 | sharp dot | yes | ZTF18abtgngl |
| H118 | 19:38:59.72 +53:45:34.0 | 2018-05-24 | Gaia only | 0.2″ |  | sharp dot | yes | ZTF18aayugha |
| H119 | 04:50:02.64 +80:14:25.1 |  | 19.82 (r) | 1.1″ |  | sharp dot |  | ZTF19acoauew |
| H120 | 02:03:03.52 +13:50:10.3 | 2018-08-23 | 19.39 (r) | 0.09″ | −17.3 | sharp dot | yes | ZTF18acaknkc |
| H121 | 03:27:23.58 -18:45:17.3 | 2018-08-27 | 19.77 (r) | 1.65″ | −18.1 | sharp dot | yes | ZTF19abpasxe |
| H122 | 06:15:23.63 -22:35:55.5 | 2018-11-26 | Gaia only | 0.6″ |  | sharp dot | yes | ZTF19aaakqjm |
| H123 | 23:54:40.87 -20:54:10.0 | 2018-08-05 | 19.59 (g) | 0.4″ |  | sharp dot |  | ZTF18abtkaly |
| H124 | 03:07:33.86 -23:08:58.3 | 2018-09-06 | 20.02 (g) | 0.94″ | −20.0 | sharp dot |  | ZTF18acccdzi |
| H125 | 09:45:39.30 -15:57:18.5 | 2018-04-05 | Gaia only | 3.46″ | −16.2 | sharp dot | yes | ZTF18aaryboy |
| H126 | 16:21:59.50 +27:11:32.6 | 2018-04-27 | 20.21 (g) | 0.05″ | −18.8 | sharp dot |  | ZTF18aaibnmn |
| H127 | 23:31:59.29 -13:40:02.1 | 2018-08-24 | 18.87 (r) | 0.04″ |  | sharp dot |  | ZTF18abtkntx |
| H128 | 10:17:33.01 -01:48:15.1 | 2018-11-15 | 19.57 (g) | 1.15″ | −18.3 | sharp dot |  | ZTF18acvgyte |
| H129 | 12:10:28.14 +53:22:30.4 | 2018-04-08 | 20.22 (r) | 1.7″ | −19.7 | sharp dot |  | ZTF18aaqdxtv |
| H130 | 03:26:38.08 -03:41:13.5 | 2018-08-13 | 19.96 (r) | 7.35″ | −16.3 | sharp dot |  | ZTF18aceafvq |
| H131 | 03:43:00.11 -03:59:28.5 | 2018-08-27 | 19.83 (r) | 0.56″ | −16.4 | sharp dot |  | ZTF18abwbjuu |
| H132 | 17:53:50.11 +77:50:33.5 | 2018-03-20 | 19.29 (r) | 0.64″ | −17.5 | sharp dot |  | ZTF18abbvrnf |
| H133 | 02:28:16.70 -25:51:45.2 | 2018-11-09 | Gaia only | 0.58″ | −20.2 | sharp dot | yes | ZTF19aabluap |
| H134 | 22:15:53.63 +33:43:30.1 | 2018-07-13 | 19.94 (r) | 0.8″ |  | sharp dot |  | ZTF18abiaxwf |
| H135 | 13:53:00.72 +74:10:09.8 | 2018-04-28 | 20.09 (g) | 0.93″ | −17.9 | sharp dot |  | ZTF18abedjrx |
| H136 | 01:43:10.59 +33:49:47.9 | 2018-08-14 | 19.15 (r) | 0.7″ |  | sharp dot | yes | ZTF18abmoiml |
| H137 | 09:17:22.56 -12:12:23.1 | 2018-11-10 | 19.77 (r) | 0.93″ | −17.7 | sharp dot |  | ZTF18aczdtey |
| H138 | 17:18:06.43 +34:00:11.5 | 2018-04-08 | 19.71 (r) | 0.06″ | −19.5 | sharp dot |  | ZTF18aalsafo |
| H139 | 00:02:35.28 -16:17:49.9 | 2018-08-21 | 19.71 (g) | 3.1″ |  | sharp dot |  | ZTF18abufgqz |
| H140 | 17:11:34.19 +41:15:33.6 | 2018-03-27 | 19.66 (g) | 0.06″ | −19.3 | sharp dot |  | ZTF18aaludjb |
| H141 | 23:16:47.40 +19:36:40.2 | 2018-06-13 | 18.88 (r) | 16.08″ | −17.6 | sharp dot |  | ZTF18abzrgam |
| H142 | 02:35:17.25 +03:50:49.3 | 2018-08-16 | 19.22 (r) | 0.37″ | −18.1 | sharp dot | yes | ZTF18abtnelk |
| H143 | 15:25:35.77 +19:55:04.4 | 2018-04-18 | 19.23 (r) | 0.15″ | −19.7 | sharp dot |  | ZTF18aaxxfjk |
| H144 | 03:18:32.59 -10:45:07.1 | 2018-08-15 | Gaia only | 0.25″ | −18.7 | sharp dot | yes | ZTF18abuqgmg |
| H145 | 14:52:27.33 +25:13:41.7 | 2018-04-09 | 20.24 (r) | 0.26″ | −20.7 | sharp dot |  | ZTF18aauvyus |
| H146 | 23:34:08.59 -14:31:41.6 | 2018-08-12 | 19.74 (g) | 0.67″ | −19.1 | sharp dot |  | ZTF18abtknjr |
| H147 | 01:32:43.41 -25:35:38.6 | 2018-09-11 | 20.13 (g) | 0.95″ | −19.1 | sharp dot |  | ZTF19abpfnrk |
| H148 | 12:10:59.72 -15:14:15.0 | 2018-04-11 | 18.42 (r) | 0.11″ | −20.4 | sharp dot |  | ZTF19aapvaqn |
| H149 | 23:49:32.67 +27:09:21.1 | 2018-06-05 | 19.33 (r) | 0.37″ | −18.8 | sharp dot |  | ZTF18abosesz |
| H150 | 18:04:29.06 +26:48:48.1 | 2018-04-09 | 18.86 (r) | 0.5″ | −18.8 | sharp dot |  | ZTF18abrxecn |
| H151 | 15:02:40.59 +10:08:04.9 | 2018-04-03 | 19.45 (g) | 0.19″ | −18.9 | sharp dot |  | ZTF19aawiwgu |
| H152 | 14:09:41.73 -10:30:25.9 | 2018-06-07 | 18.89 (g) | 0.06″ | −21.4 | sharp dot |  | ZTF19aaapglm |
| H153 | 13:48:27.84 +07:31:00.4 | 2018-04-09 | 20.31 (r) | 2.0″ | −21.0 | sharp dot |  | ZTF18acryitg |
| H154 | 01:08:39.49 +00:31:47.9 | 2018-07-19 | 19.35 (g) | 0.1″ | −20.0 | sharp dot | yes | ZTF18abolqnp |
| H155 | 04:29:06.14 -03:29:11.9 | 2018-09-06 | 20.42 (g) | 3.59″ | −18.6 | sharp dot |  | ZTF18abxisbb |
| H156 | 22:17:37.84 -16:42:51.1 | 2018-09-14 | 20.2 (r) | 5.7″ |  | sharp dot |  | ZTF18acetmno |
| H157 | 21:56:02.73 +08:22:52.9 | 2018-06-24 | Gaia only | 0.37″ | −19.1 | sharp dot | yes | ZTF18abtjrtj |
| H158 | 08:16:13.82 +42:37:39.6 | 2018-11-10 | Gaia only | 0.2″ | −19.9 | sharp dot | yes | ZTF18abttnio |
| H159 | 09:40:46.44 +60:23:15.2 | 2018-04-10 | Gaia only | 3.83″ | −17.2 | sharp dot | yes | ZTF19aahuhbr |
| H160 | 04:12:38.94 -07:41:23.5 | 2018-09-05 | Gaia only | 0.06″ | −18.6 | sharp dot | yes | ZTF18acmynbb |
| H161 | 08:36:19.61 -06:45:07.8 | 2018-11-01 | Gaia only | 0.88″ | −18.7 | sharp dot | yes | ZTF20aaizcwg |
| H162 | 16:52:31.41 +39:12:50.8 | 2018-05-08 | 19.94 (r) | 0.45″ | −17.1 | sharp dot |  | ZTF18aasnxwy |
| H163 | 18:04:58.71 +25:40:37.9 | 2018-06-03 | 20.2 (r) | 0.75″ | −19.0 | sharp dot |  | ZTF18absrurh |
| H164 | 13:22:02.93 -20:27:22.3 | 2018-06-09 | Gaia only | 5.43″ | −19.9 | sharp dot | yes | ZTF19aavygyd |
| H165 | 10:12:24.96 +30:05:58.2 | 2018-04-29 | 19.66 (g) | 0.81″ | −18.8 | sharp dot |  | ZTF18aakmoxg |
| H166 | 16:29:00.62 +66:40:27.1 | 2018-03-27 | 19.58 (g) | 0.03″ | −19.1 | sharp dot |  | ZTF18aawfqlc |
| H167 | 01:10:53.37 +41:32:27.2 | 2018-06-14 | 20.66 (r) | 1.6″ |  | sharp dot | yes | ZTF18abtrwix |
| H168 | 12:47:51.90 +58:08:37.6 | 2018-04-29 | 21.03 (g) | 1.79″ | −18.9 | sharp dot |  | ZTF18aaujjmd |
| H169 | 01:13:23.94 +37:51:14.2 | 2018-06-17 | Gaia only | 5.0″ |  | sharp dot | yes | ZTF18abtrvsj |
| H170 | 09:37:05.19 -02:00:02.5 | 2018-11-10 | 20.45 (g) | 1.38″ | −17.1 | sharp dot |  | ZTF19aabxcxv |
| H171 | 03:47:52.97 -17:22:59.7 | 2018-08-13 | Gaia only | 0.19″ | −19.4 | sharp dot | yes | ZTF20acisykr |
| H172 | 00:57:24.51 -12:02:18.2 | 2018-08-22 | 20.41 (r) | 0.92″ | −19.8 | sharp dot |  | ZTF18abwpvlg |
| H173 | 15:23:48.51 +40:05:21.9 | 2018-06-27 | 20.71 (g) | 3.74″ | −17.9 | sharp dot |  | ZTF19aalrgoy |
| H174 | 10:24:58.22 -03:51:36.7 | 2018-04-09 | 19.79 (r) | 0.67″ | −19.6 | sharp dot | yes | ZTF18acxfise |
| H175 | 02:46:18.08 +33:28:39.7 | 2018-08-12 | 20.53 (r) | 0.9″ |  | sharp dot |  | ZTF18abuneef |
| H176 | 21:36:15.14 -03:57:37.7 | 2018-06-19 | 20.22 (g) | 0.22″ | −18.8 | sharp dot |  | ZTF19abiyqtb |
| H177 | 12:29:14.27 +24:30:43.7 | 2018-04-11 | 20.17 (r) | 0.44″ | −17.8 | sharp dot |  | ZTF18acppyfl |
| H178 | 10:26:15.98 +07:17:06.2 | 2018-11-25 | Gaia only | 0.21″ | −19.0 | sharp dot | yes | ZTF19aartaea |
| H179 | 12:51:10.88 -05:23:07.7 | 2018-11-16 | 20.24 (r) | 2.13″ | −19.3 | sharp dot |  | ZTF19aatkydb |
| H180 | 17:56:46.12 +09:29:05.0 | 2018-04-11 | 19.54 (r) | 0.6″ |  | sharp dot |  | ZTF18ablqspk |
| H181 | 22:00:44.04 +17:20:45.6 | 2018-06-06 | 20.02 (r) | 3.04″ | −16.8 | sharp dot |  | ZTF19aawfdld |
| H182 | 00:14:21.26 -07:31:29.8 | 2018-08-15 | 20.84 (g) | 3.87″ | −18.3 | sharp dot |  | ZTF18abvcvic |
| H183 | 22:27:35.48 +02:48:52.6 | 2018-06-13 | Gaia only | 0.35″ | −19.1 | sharp dot | yes | ZTF19abctlqi |
| H184 | 14:33:04.68 +72:27:03.8 | 2018-04-08 | 20.31 (r) | 0.64″ | −21.0 | sharp dot |  | ZTF18aaykfcr |
| H185 | 23:44:52.21 +30:59:19.1 | 2018-06-13 | 19.91 (r) | 0.21″ | −15.1 | sharp dot |  | ZTF18abtpvoz |
| H186 | 00:59:39.40 -01:36:21.9 | 2018-11-09 | 19.42 (r) | 0.55″ | −17.3 | sharp dot |  | ZTF18abupdjn |
| H187 | 00:36:13.55 +18:36:30.8 | 2018-07-05 | 20.47 (r) | 1.61″ | −18.7 | sharp dot |  | ZTF18abtxdnc |
| H188 | 07:44:14.39 +69:39:37.1 | 2018-09-01 | 20.47 (g) | 0.76″ | −19.2 | sharp dot |  | ZTF18acanvdf |
| H189 | 06:55:55.50 +42:41:33.1 | 2018-04-15 | Gaia only | 2.8″ | −18.5 | sharp dot | yes | ZTF18aaoathy |
| H190 | 00:31:18.89 +26:35:33.8 | 2018-08-04 | 19.19 (g) | 4.3″ | −18.7 | sharp dot |  | ZTF18abtyqxm |
| H191 | 13:39:31.47 +65:05:04.9 | 2018-04-03 | 20.53 (g) | 0.41″ | −19.9 | sharp dot |  | ZTF19aaafhgd |
| H192 | 04:58:25.08 -06:14:38.6 | 2018-09-10 | 20.3 (g) | 0.76″ | −19.7 | sharp dot |  | ZTF18acemwjk |
| H193 | 12:32:45.45 +68:06:54.6 | 2018-04-19 | 21.25 (g) | 2.05″ | −19.7 | sharp dot |  | ZTF18abhgsdy |
| H194 | 09:54:56.96 -03:57:07.4 | 2018-11-15 | 20.53 (g) | 1.65″ | −18.6 | sharp dot |  | ZTF19aaaopnu |
| H195 | 23:54:33.14 +32:58:53.8 | 2018-06-06 | 20.63 (g) | 2.51″ | −19.1 | sharp dot |  | ZTF18abgucnq |
| H196 | 01:27:07.70 +01:32:46.4 | 2018-08-06 | 19.83 (r) | 0.54″ | −17.7 | sharp dot |  | ZTF18abtytgr |
| H197 | 01:17:02.46 -15:53:25.1 | 2018-08-31 | 20.72 (r) | 0.92″ | −20.5 | sharp dot |  | ZTF19abjqorq |
| H198 | 22:53:16.33 +08:00:17.5 | 2018-07-06 | Gaia only | 2.22″ | −17.8 | sharp dot | yes | ZTF18acavamy |
| H199 | 00:03:56.31 -05:15:48.1 | 2018-08-06 | 20.56 (r) | 0.96″ | −18.4 | sharp dot |  | ZTF19abiysjy |
| H200 | 13:42:37.49 +42:32:33.2 | 2018-03-28 | 20.45 (g) | 0.04″ | −18.9 | sharp dot |  | ZTF18aaietxi |
| H201 | 14:22:22.62 +01:49:49.1 | 2018-04-10 | Gaia only | 6.25″ | −18.7 | sharp dot | yes | ZTF19aawiqha |
| H202 | 21:11:41.74 -08:13:03.4 | 2018-08-08 | 21.13 (r) | 1.58″ | −17.9 | sharp dot |  | ZTF19abioirw |
| H203 | 10:11:19.53 +07:56:24.1 | 2018-04-09 | 20.75 (r) | 0.83″ | −18.4 | sharp dot |  | ZTF19aacxric |
| H204 | 01:05:01.59 -02:54:33.5 | 2018-08-04 | 19.49 (r) | 0.29″ | −18.8 | sharp dot |  | ZTF19abuahpg |
| H205 | 01:53:01.05 +05:26:32.7 | 2018-09-03 | 20.82 (r) | 1.16″ | −18.7 | sharp dot |  | ZTF18acalmzo |
| H206 | 17:07:22.03 +19:58:51.3 | 2018-04-29 | Gaia only | 4.39″ | −18.5 | sharp dot | yes | ZTF19aascxqx |
| H207 | 16:29:57.00 +43:59:38.2 | 2018-04-23 | 20.55 (r) | 0.32″ | −19.5 | sharp dot |  | ZTF18aaiyhpi |
| H208 | 16:09:24.65 +42:06:24.9 | 2018-04-03 | 20.15 (g) | 1.16″ | −19.3 | sharp dot |  | ZTF18aanoxvu |
| H209 | 16:48:44.95 +67:13:34.5 | 2018-04-28 | 20.89 (g) | 0.04″ | −18.5 | sharp dot |  | ZTF18aaudlxy |
| H210 | 02:23:03.49 -11:32:00.3 | 2018-08-14 | 20.87 (r) | 0.9″ | −19.9 | sharp dot |  | ZTF18actafdq |
| H211 | 23:37:48.46 +00:34:13.1 | 2018-08-05 | 20.64 (r) | 6.57″ | −17.6 | sharp dot |  | ZTF18acekajp |
| H212 | 00:40:27.77 +18:16:53.5 | 2018-06-14 | 20.95 (r) | 3.08″ | −17.1 | sharp dot |  | ZTF18abtpvka |
| H213 | 00:50:15.68 +21:42:38.0 | 2018-06-11 | 19.68 (g) | 0.07″ | −18.3 | sharp dot | yes | ZTF18abtrqav |
| H214 | 02:30:02.76 +32:49:26.1 | 2018-08-12 | 20.72 (r) | 3.1″ |  | sharp dot |  | ZTF18acamogy |
| H215 | 02:38:42.91 +15:53:11.6 | 2018-08-10 | 20.82 (g) | 1.81″ | −18.4 | sharp dot |  | ZTF18abyctqi |
| H216 | 06:10:06.08 +69:57:07.3 | 2018-08-17 | 20.4 (g) | 1.12″ |  | sharp dot |  | ZTF18abxwbsv |
| H217 | 17:25:53.39 +44:12:51.3 | 2018-03-21 | 20.71 (r) | 0.13″ | −19.5 | sharp dot |  | ZTF18aampfml |
| H218 | 17:48:44.98 +46:54:50.8 | 2018-03-21 | 20.92 (r) | 0.51″ | −19.4 | sharp dot |  | ZTF18aanurxp |
| H219 | 15:23:56.30 +53:17:32.9 | 2018-04-03 | 20.39 (g) | 0.09″ | −19.5 | sharp dot |  | ZTF18aaymqrv |
| H220 | 23:06:36.24 +26:58:10.7 | 2018-06-06 | 20.57 (g) | 4.42″ | −18.1 | sharp dot |  | ZTF18abilmpb |
| H221 | 22:41:24.00 +27:23:44.0 | 2018-05-19 | 20.42 (r) | 0.8″ | −18.2 | sharp dot |  | ZTF19abdqamv |
| H222 | 17:22:58.91 +54:01:45.6 | 2018-04-01 | 20.86 (g) | 0.26″ | −19.4 | sharp dot |  | ZTF18aazyvwv |
| H223 | 23:52:03.18 +10:51:29.7 | 2018-07-20 | 19.76 (r) | 0.16″ | −20.0 | sharp dot |  | ZTF19abizlle |
| H224 | 22:53:05.04 +21:31:43.4 | 2018-06-05 | 20.86 (r) | 3.54″ | −16.6 | sharp dot |  | ZTF19abjnwls |
| H225 | 14:40:35.31 +30:13:36.0 | 2018-03-21 | 20.95 (r) | 0.11″ | −19.8 | sharp dot |  | ZTF18aaiatvv |
| H226 | 18:27:03.63 +36:35:05.3 | 2018-02-13 | Gaia only | 0.23″ | −19.1 | sharp dot | yes | ZTF18abdjwql |
| H227 | 01:11:39.26 +11:01:56.7 | 2018-08-01 | Gaia only | 0.14″ |  | sharp dot | yes | ZTF20acwierr |
| H228 | 21:08:56.91 +27:42:12.8 | 2018-03-28 | Gaia only | 0.2″ |  | sharp dot | yes | ZTF19abbwvnd |
| H229 | 12:13:16.47 +23:31:40.1 | 2018-05-11 | 20.95 (g) | 2.15″ | −19.5 | sharp dot |  | ZTF18aarcjie |
| H230 | 10:10:57.08 +06:39:01.5 | 2018-11-03 | 20.81 (g) | 1.62″ | −18.0 | sharp dot |  | ZTF20aaotccv |
| H231 | 12:18:12.26 +26:15:43.0 | 2018-04-27 | Gaia only | 1.05″ | −19.6 | sharp dot | yes | ZTF18aarcfsf |

## All light curves and photos

Red: red light, green: green light, brown: infrared. The blue bands are the months whose photos went into the master pictures. Then the galaxy in colour (40″ wide), the photo of the time when it shone, a later photo, and the difference.

![Light curves and photos, page 1](photos_1.jpg)

![Light curves and photos, page 2](photos_2.jpg)

![Light curves and photos, page 3](photos_3.jpg)

![Light curves and photos, page 4](photos_4.jpg)

![Light curves and photos, page 5](photos_5.jpg)

![Light curves and photos, page 6](photos_6.jpg)

![Light curves and photos, page 7](photos_7.jpg)

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: ZTF (Palomar Observatory, Caltech/IPAC), through the ALeRCE broker, the SNAD light curve service and IRSA; Gaia DR4 (ESA/Gaia/DPAC). Galaxy pictures: Legacy Surveys / D. Lang (Perimeter Institute) and Pan-STARRS1 through CDS. Galaxy sizes and distances: Legacy Surveys DR9 and DR10 at NOIRLab's Astro Data Lab. Infrared colours: WISE. Also used: Transient Name Server, Open Supernova Catalog, SIMBAD, VizieR, VSX, Milliquas.
