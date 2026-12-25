# 95 probable supernovae hidden in the survey's own master pictures

In 2018 the Zwicky Transient Facility (ZTF) in California started to photograph the northern sky every few nights. It finds exploding stars by comparing each new photo with a *master picture* of the same spot, built from photos of the first months. If a star was exploding just then, its light went into the master. From that day on, the survey sees the opposite of an explosion: light that is *missing*, night after night, for years.

This is a list of 95 such places. In each one the light went missing for good, the public ZTF photos of 2018 show a source there that fades away, and it sits on a galaxy. None is in the official register of new stars (Transient Name Server) or in the other lists named below.

![Six examples](examples.jpg)

*Left: the master picture, with the explosion in it. Second: the middle value of later photos of the same field. Third: the galaxy. Right: the brightness in the public ZTF data. The marks point at the spot. In the colour picture of H36 a green dot sits on the spot, so that other telescope may have caught it too.*

## Two at once: H26

![H26 and Gaia18bjh](two_at_once.jpg)

On 29 May 2018 the Gaia satellite's alert team reported a new star, Gaia18bjh (AT 2018ceo), in the outskirts of the giant galaxy LEDA 163364. The same ZTF master picture holds a second and stronger one, 11″ away: H26. It was still brightening when Gaia18bjh was already fading, and was brightest around 9 June 2018. So two probable supernovae shone in one galaxy at the same time, or at least in the same direction, and I found only one of them in the lists.

## How they were found

1. The ALeRCE broker keeps all public ZTF alerts. I asked it for every object that *began* as missing light, stayed for more than 500 days and never changed much: about 540,000, most of them stars in the Milky Way or errors.
2. Of these I kept the places away from the Milky Way whose nearest Pan-STARRS source is a galaxy, 0.7″ to 12″ from its centre, with at least 10 detections over more than a year against one master, of which 97 % or more are negative.
3. The source had to fade in the public light curves of 2018: by at least 0.35 magnitudes with high significance, or out of sight. The fade must survive when any single night is taken out.
4. Anything within 10″ of an entry in a list of known events was taken out. 104 of the places that passed step 3 were such known events.
5. I looked at a picture of every galaxy. 31 places without a clear galaxy, with a star at the spot, or with another doubt are in [less_certain.csv](less_certain.csv) and are not counted.

## Why I think they are supernovae

- **The same search finds the known ones.** 104 places passed the same tests and are already in the lists. 33 of them have a type from a spectrum or a similar judgement: 32 are supernovae and the other one is an ILRT, a rarer and fainter kind of outburst. None is a flaring star or an active galaxy core.
- **Ordinary sources do not pass.** I put 149 ordinary sources of similar brightness near these places through the fading test. None passed.
- **They are as bright as supernovae.** For 73 the distance of the galaxy is known or can be estimated from its colours. The true brightness is −18.9 in the middle, and half of them lie at −19.6 to −18.0. For the known ones it is −18.5. Most of these distances are estimates (only 10 are measured), so single values can be well off.
- **They sit in the same parts of galaxies.** The middle distance from the centre is 0.95 times the half-light radius of the galaxy. For the known ones it is 0.99.
- **Nothing else is known there.** No match within 5″ in the VSX catalogue of variable stars, the Milliquas catalogue of active galaxies or the Catalina list of variable stars. ALeRCE has no ZTF object at any of these places that began as new light.

## What is not proven

- The search is not finished. Spots right at the centre of a galaxy, and many fainter ones, are still to be tested. The fading test is also picky: only about four in ten of the known supernovae in the harvest pass it, and of the six events from the [Gaia list](../supernovae/README.md) that left missing light only one does (H22 here is S216 there, found twice in two different ways).
- There is no spectrum of any of them, and now nobody can take one. They stay *probable*.
- "Not in the lists" means: Transient Name Server (full public list of 25 December 2026 and the hourly additions of that day up to 19:00 UT), Open Supernova Catalog, the SNAD catalogue, the Catalina survey's lists, MASTER, the ZTF Bright Transient Survey, the catalogue of 12,993 ZTF light curves by Garretson and others (2021) and the CBAT list, on 25 December 2026. The ZTF team may well have some of them in its own files.
- H2, H35 and H37 are less than 0.7″ from the centre of their galaxy, so a flare of the core is possible there.
- A few could be other rare outbursts, or flaring stars of our own galaxy that happen to lie in front of another one.
- The survey's masters only caught what was bright in the first months, so this list says little about how many supernovae were missed in all.

## What was known before

That supernovae can sit in ZTF's masters is not my discovery. The ZTF team dealt with it for its type Ia sample ([Dhawan and others 2021](https://arxiv.org/abs/2110.07256)), and the Fink team described the flat negative light curves it leaves behind ([2026](https://arxiv.org/abs/2603.29511)). The SNAD team found unreported supernovae of 2018 in the public ZTF light curves, and noted that for three of them the master held the explosion ([Aleo and others 2021](https://arxiv.org/abs/2111.11555)); events in their catalogue are left out here. I have not found an earlier search that starts from the missing light. If you know of one, or if one of these is on a list I did not check, please open an issue and I will credit it.

## The files

| File | What is in it |
|---|---|
| [list.csv](list.csv) | the 95 events with places, dates, brightness, galaxy |
| [light_curves.csv](light_curves.csv) | the public ZTF brightness measurements, 2018 to early 2020, one filter per event |
| [less_certain.csv](less_certain.csv) | 31 more that did not make the list, and why |

"Brightest seen" is the brightest moment in the public photos. The real peak may have been earlier. Brightness is that of the explosion alone, without its galaxy, in the first 25 days of public photos.

| Name | Place (J2000) | Brightest seen | Brightness | Fades by | From the centre | True brightness | ZTF name |
|---|---|---|---|---|---|---|---|
| H1 | 16:55:09.11 -19:51:36.4 | 2018-06-20 | 18.31 (r) | 1.83 | 5.9″ |  | ZTF18abjyang |
| H2 | 16:01:59.32 +15:57:50.1 | 2018-04-10 | 17.7 (r) | 1.45 | 0.57″ | −19.8 | ZTF18abgugud |
| H3 | 22:39:59.72 +31:43:33.1 | 2018-05-25 | 18.71 (r) | 0.78 | 1.08″ | −19.3 | ZTF18abckpwp |
| H4 | 03:56:07.15 +34:32:37.3 | 2018-09-09 | 18.3 (r) | 1.85 | 10.8″ |  | ZTF18acaksrq |
| H5 | 15:28:03.24 +53:33:22.6 | 2018-03-21 | 19.03 (r) | 0.52 | 1.57″ | −18.0 | ZTF18aakuqee |
| H6 | 17:32:15.75 +27:03:51.2 | 2018-04-08 | 19.58 (r) | 0.68 | 1.86″ | −19.5 | ZTF18aamnquz |
| H7 | 16:31:11.40 +41:52:07.7 | 2018-04-03 | 18.58 (g) | 0.93 | 0.71″ | −19.5 | ZTF18aarusil |
| H8 | 14:50:56.49 +14:27:47.1 | 2018-04-10 | 19.51 (r) | 0.58 | 1.26″ | −19.7 | ZTF18aauwntn |
| H9 | 20:18:55.28 +07:51:09.2 | 2018-04-17 | 18.69 (r) | out of sight | 4.0″ |  | ZTF18abfkpxw |
| H10 | 04:12:41.54 +36:27:21.4 | 2018-08-15 | 18.48 (r) | 1.45 | 8.9″ |  | ZTF18acsjioc |
| H11 | 05:07:28.24 +72:52:35.7 | 2018-08-18 | 18.76 (r) | out of sight | 4.9″ |  | ZTF18abtmxqy |
| H12 | 08:41:44.04 +73:18:24.7 | 2018-04-11 | 18.13 (r) | 0.86 | 1.1″ | −19.6 | ZTF18acccaxn |
| H13 | 17:31:11.78 +65:08:14.2 | 2018-03-21 | 20.09 (r) | 0.48 | 1.17″ | −17.6 | ZTF18aaiywzk |
| H14 | 16:26:30.71 +31:30:33.8 | 2018-04-14 | 19.03 (r) | 1.9 | 4.75″ | −18.9 | ZTF18aajrduw |
| H15 | 17:37:11.61 +29:17:50.9 | 2018-04-08 | 19.26 (r) | 0.42 | 1.04″ | −19.5 | ZTF18aajazyz |
| H16 | 03:12:27.27 -27:08:11.9 | 2018-09-05 | 19.48 (g) | out of sight | 15.54″ | −17.4 | ZTF18acbyybn |
| H17 | 22:43:40.66 +19:42:26.7 | 2018-06-08 | 19.83 (g) | 0.44 | 3.78″ | −16.2 | ZTF18abjgyan |
| H18 | 16:53:37.44 +37:26:44.1 | 2018-03-27 | 19.72 (g) | 0.85 | 2.07″ | −18.9 | ZTF18aagrhvc |
| H19 | 02:45:05.80 -06:05:44.3 | 2018-08-18 | 18.9 (r) | out of sight | 5.5″ | −18.8 | ZTF18abvldqm |
| H20 | 13:54:19.54 +07:22:53.6 | 2018-04-10 | 18.98 (r) | out of sight | 18.85″ | −18.7 | ZTF18abcedbj |
| H21 | 22:39:07.72 +27:54:11.3 | 2018-05-19 | 19.38 (r) | 2.02 | 1.3″ | −19.0 | ZTF18abtpgtg |
| H22 | 08:17:58.38 -09:15:28.7 | 2018-11-04 | 19.24 (g) | out of sight | 4.4″ |  | ZTF18aczdmte |
| H23 | 21:49:35.08 +19:38:21.4 | 2018-05-18 | 19.57 (r) | 1.02 | 1.55″ | −20.1 | ZTF18abascyv |
| H24 | 00:02:21.86 +22:56:10.1 | 2018-06-14 | 18.94 (r) | 1.77 | 2.09″ | −19.8 | ZTF18abumbiw |
| H25 | 09:01:22.47 -16:43:56.3 | 2018-11-21 | 19.3 (r) | out of sight | 7.3″ |  | ZTF19aanwgbg |
| H26 | 21:45:55.81 -12:18:14.4 |  | 18.74 (g) | 1.36 | 6.71″ | −18.2 | ZTF18abvbdan |
| H27 | 23:24:18.05 +48:35:17.2 | 2018-06-12 | 19.12 (r) | 0.78 | 1.1″ |  | ZTF18abvuast |
| H28 | 22:54:02.05 +30:05:47.1 | 2018-05-18 | 18.63 (r) | out of sight | 1.87″ | −17.9 | ZTF18abcnnhg |
| H29 | 15:38:21.09 +38:01:01.4 | 2018-04-11 | 19.33 (r) | 1.04 | 2.74″ | −19.7 | ZTF18aamoklo |
| H30 | 12:26:03.77 +59:14:50.8 | 2018-04-11 | 20.04 (r) | 1.23 | 2.02″ | −15.6 | ZTF18aaqkvtt |
| H31 | 16:32:36.53 +52:18:49.3 | 2018-03-21 | 20.43 (r) | 0.84 | 4.27″ | −18.9 | ZTF18aaltxke |
| H32 | 11:32:44.52 +59:51:01.3 | 2018-04-11 | 19.8 (r) | 1.64 | 0.78″ | −20.5 | ZTF18aautlqr |
| H33 | 17:12:37.25 -05:56:40.3 |  | 18.56 (r) | 2.4 | 6.0″ |  | ZTF19aavtllz |
| H34 | 21:55:38.41 +32:47:59.3 | 2018-06-24 | 19.0 (r) | 2.11 | 5.5″ |  | ZTF18abmaqld |
| H35 | 10:13:32.94 +58:14:44.2 | 2018-03-28 | 19.56 (g) | 0.55 | 0.37″ | −18.0 | ZTF18acegdvh |
| H36 | 17:11:16.85 +61:13:27.7 | 2018-04-08 | 19.11 (r) | out of sight | 5.06″ | −19.3 | ZTF18aasnyal |
| H37 | 15:48:56.65 +31:41:52.8 | 2018-03-21 | 20.07 (r) | 0.39 | 0.69″ | −20.1 | ZTF18aagrhzh |
| H38 | 21:36:36.61 +30:38:41.1 | 2018-05-11 | 19.09 (r) | 2.03 | 3.2″ |  | ZTF18abrnvuw |
| H39 | 14:56:58.12 +36:36:33.1 | 2018-04-02 | 19.85 (g) | 0.42 | 0.84″ | −18.2 | ZTF18aaiabbi |
| H40 | 03:05:29.59 -07:35:56.5 | 2018-08-15 | 19.52 (r) | out of sight | 6.63″ | −18.9 | ZTF18abvfvgp |
| H41 | 16:47:46.29 +46:58:57.3 | 2018-04-08 | 20.04 (r) | 1.7 | 6.63″ | −19.4 | ZTF18aarpvva |
| H42 | 22:31:35.44 -11:56:05.9 | 2018-06-13 | 18.63 (g) | out of sight | 2.98″ | −19.1 | ZTF18acauooh |
| H43 | 04:53:23.29 -09:11:24.8 | 2018-09-10 | 19.36 (g) | 1.02 | 3.64″ | −18.4 | ZTF18adbdnys |
| H44 | 05:15:39.34 -13:27:24.8 | 2018-09-07 | 19.23 (r) | 1.5 | 12.94″ | −17.4 | ZTF19aabmfst |
| H45 | 10:29:26.17 +56:14:05.3 | 2018-04-11 | 19.59 (r) | 1.83 | 7.45″ | −19.1 | ZTF18aazwuqy |
| H46 | 14:55:17.82 +59:29:07.5 | 2018-04-23 | 19.86 (r) | 0.52 | 1.34″ | −19.0 | ZTF18aajpolm |
| H47 | 23:27:16.15 +32:01:24.9 | 2018-06-13 | 18.99 (r) | 1.12 | 3.8″ | −18.6 | ZTF18abvzkvu |
| H48 | 23:58:33.91 +47:23:46.7 | 2018-06-02 | 19.46 (r) | 0.52 | 3.3″ |  | ZTF18abgtfyd |
| H49 | 23:34:43.64 +28:39:48.4 | 2018-06-25 | 19.88 (r) | 1.08 | 1.9″ | −19.3 | ZTF18acxgnsa |
| H50 | 17:46:48.76 +25:49:12.8 | 2018-04-11 | 19.91 (r) | out of sight | 3.76″ | −19.2 | ZTF18aapcpez |
| H51 | 14:39:49.80 +10:08:42.5 | 2018-04-10 | 19.2 (r) | 0.78 | 2.6″ | −17.6 | ZTF19aaomlqm |
| H52 | 04:08:46.58 +02:56:47.9 | 2018-08-27 | 19.05 (r) | out of sight | 4.02″ | −18.7 | ZTF19abyemgl |
| H53 | 19:41:20.96 +64:22:15.6 | 2018-05-06 | 20.31 (g) | 0.87 | 0.74″ | −20.2 | ZTF18abapima |
| H54 | 17:13:11.19 +25:55:47.4 | 2018-04-14 | 19.87 (r) | 1.35 | 10.09″ | −17.1 | ZTF18aaylrcw |
| H55 | 18:34:16.98 +65:20:57.7 | 2018-04-27 | 21.34 (g) | 0.38 | 0.72″ | −19.9 | ZTF18aaudrfj |
| H56 | 00:47:00.73 -03:41:46.5 | 2018-08-15 | 19.91 (r) | out of sight | 3.5″ |  | ZTF18abxgfgk |
| H57 | 18:00:23.51 +55:35:00.1 | 2018-05-11 | 20.16 (r) | 0.57 | 1.27″ | −16.8 | ZTF18aavlrqz |
| H58 | 15:13:54.84 +08:41:48.7 | 2018-04-14 | 19.86 (r) | 1.5 | 1.52″ | −20.9 | ZTF18aagrmtb |
| H59 | 18:38:37.70 +42:52:17.6 | 2018-03-21 | 19.7 (r) | 0.71 | 3.09″ | −18.8 | ZTF18aasllkh |
| H60 | 01:27:14.28 -05:01:23.5 | 2018-08-23 | 19.92 (r) | 0.96 | 1.66″ | −19.3 | ZTF18abtzieg |
| H61 | 03:57:34.74 +25:18:39.9 | 2018-11-07 | 19.29 (r) | 0.91 | 0.8″ |  | ZTF19abutbrq |
| H62 | 00:42:06.81 +37:07:24.0 | 2018-06-05 | 19.7 (r) | 1.17 | 6.0″ |  | ZTF18abmonjs |
| H63 | 00:51:08.34 +32:46:31.1 | 2018-06-25 | 19.2 (r) | out of sight | 4.68″ | −19.8 | ZTF18abvkpxn |
| H64 | 16:24:29.75 +64:42:04.9 | 2018-03-26 | 21.0 (g) | 0.66 | 1.37″ | −19.8 | ZTF18aasbkcs |
| H65 | 18:33:19.29 +33:57:57.9 | 2018-04-14 | 20.65 (r) | 0.55 | 0.73″ | −18.8 | ZTF18aavkyrc |
| H66 | 13:15:41.44 +11:11:58.9 | 2018-04-09 | 20.07 (r) | 1.09 | 5.13″ | −19.2 | ZTF18acnolfa |
| H67 | 17:16:45.02 +42:08:50.8 | 2018-04-01 | 19.97 (g) | 0.44 | 2.6″ | −16.5 | ZTF18aainalt |
| H68 | 18:12:59.91 +33:29:37.4 | 2018-05-08 | 20.2 (r) | 0.58 | 5.61″ | −16.6 | ZTF18absmgsf |
| H69 | 17:18:58.18 +28:25:01.8 | 2018-03-27 | 20.7 (g) | 0.48 | 0.8″ |  | ZTF18aaogknn |
| H70 | 15:14:37.93 +37:33:39.0 | 2018-04-06 | 20.5 (r) | 0.36 | 0.92″ | −17.3 | ZTF18aalsxqd |
| H71 | 05:57:29.22 -10:37:51.3 | 2018-09-07 | 20.03 (r) | 0.92 | 1.1″ |  | ZTF20aagrwci |
| H72 | 15:11:04.89 +36:50:43.1 | 2018-03-21 | 20.5 (r) | out of sight | 7.51″ | −19.7 | ZTF18aajzkey |
| H73 | 11:41:26.54 +61:15:17.8 | 2018-04-08 | 20.36 (r) | out of sight | 4.14″ | −19.9 | ZTF18aatvysl |
| H74 | 02:45:08.65 +25:59:04.4 | 2018-09-08 | 19.56 (r) | 1.79 | 3.2″ |  | ZTF19aaintlg |
| H75 | 16:38:43.26 +36:59:13.2 | 2018-04-03 | 20.78 (g) | 0.36 | 1.33″ | −18.5 | ZTF18aamotxr |
| H76 | 00:11:25.38 -03:54:50.5 | 2018-08-06 | 19.3 (r) | out of sight | 4.74″ | −20.3 | ZTF19abehglu |
| H77 | 23:06:07.95 -03:05:27.2 | 2018-08-05 | 19.76 (r) | 1.02 | 0.76″ | −19.5 | ZTF19aayikkn |
| H78 | 16:20:03.94 +25:04:38.2 | 2018-03-21 | 20.8 (r) | 0.43 | 1.04″ | −17.9 | ZTF18aamfpfw |
| H79 | 22:07:26.87 -01:22:35.9 |  | 20.08 (r) | 1.28 | 1.87″ | −19.2 | ZTF19abctjrs |
| H80 | 18:49:12.28 +44:16:48.8 | 2018-03-27 | 20.22 (g) | 1.76 | 3.38″ | −18.9 | ZTF18aasnkwl |
| H81 | 03:06:20.63 +20:17:42.2 | 2018-08-10 | 19.43 (r) | 1.2 | 5.3″ |  | ZTF18acuizeh |
| H82 | 00:19:21.68 +44:12:37.7 | 2018-06-14 | 20.3 (r) | 1.42 | 6.5″ |  | ZTF18abvuesy |
| H83 | 16:25:20.59 +48:18:25.3 | 2018-04-11 | 20.97 (r) | 0.52 | 1.0″ | −20.3 | ZTF18aaymrhn |
| H84 | 17:27:05.04 +36:04:21.4 | 2018-04-03 | 20.8 (g) | 0.5 | 1.18″ | −19.2 | ZTF18aaohqpt |
| H85 | 00:10:40.80 +21:39:55.5 | 2018-06-05 | 19.63 (r) | 0.71 | 1.75″ | −16.7 | ZTF19abkdefs |
| H86 | 16:38:02.44 +60:28:02.8 | 2018-04-11 | 20.67 (r) | 0.96 | 0.84″ | −17.4 | ZTF18aaunuhg |
| H87 | 18:20:05.76 +35:49:48.1 | 2018-03-21 | 20.86 (r) | 0.77 | 1.96″ | −17.6 | ZTF18aaoktdu |
| H88 | 16:17:37.44 +41:26:50.6 | 2018-04-14 | 20.71 (r) | 0.91 | 12.8″ | −21.6 | ZTF18aayvjec |
| H89 | 18:58:34.49 +45:07:11.3 | 2018-04-03 | 20.13 (g) | 0.73 | 1.48″ | −18.3 | ZTF18aauejcn |
| H90 | 02:04:17.21 +41:10:21.4 | 2018-06-20 | 19.95 (g) | 1.21 | 1.8″ |  | ZTF19abxuvln |
| H91 | 16:59:32.26 +23:22:14.7 | 2018-04-02 | 20.87 (g) | 0.83 | 1.25″ | −19.8 | ZTF18aarpasu |
| H92 | 14:29:40.02 +32:39:09.9 | 2018-03-27 | 20.73 (g) | 0.68 | 2.87″ | −18.7 | ZTF18aaiaxnf |
| H93 | 16:31:27.87 +28:41:40.8 | 2018-03-21 | 21.08 (r) | 0.51 | 1.63″ | −17.7 | ZTF18aagrdrx |
| H94 | 17:09:30.35 +42:33:39.4 | 2018-03-30 | 21.11 (g) | 0.51 | 1.04″ | −18.9 | ZTF18abagdyc |
| H95 | 19:16:39.58 +45:15:58.1 | 2018-03-27 | 20.29 (g) | 1.31 | 1.2″ |  | ZTF18aavulxl |

## All light curves and galaxies

Red: red light, green: green light, brown: infrared. The blue bands are the months whose photos went into the master pictures. The galaxy pictures are 40″ wide.

![light curves](curves_1.jpg)

![galaxies](galaxies_1.jpg)

![light curves](curves_2.jpg)

![galaxies](galaxies_2.jpg)

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: ZTF (Palomar Observatory, Caltech/IPAC), through the ALeRCE broker, the SNAD light curve service and IRSA. Galaxy pictures: Legacy Surveys / D. Lang (Perimeter Institute) and Pan-STARRS1 through CDS. Galaxy sizes and distances: Legacy Surveys DR9 and DR10 at NOIRLab's Astro Data Lab. Also used: Transient Name Server, Open Supernova Catalog, SIMBAD, VizieR.
