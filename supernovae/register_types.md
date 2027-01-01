# 278 explosions that had no official type

![Twelve of them in their galaxies](register_types.jpg)

*Twelve of the 278. The circle marks the place of the explosion. Photos: DESI Legacy Imaging Surveys.*

Written 28 December 2026. The world's register of new lights in the sky (the [Transient Name Server](https://www.wis-tns.org)) holds many thousands of explosions that somebody found, but that never got an official type. There was no telescope time to take a proper spectrum, and now they are gone.

But the Gaia satellite had looked at many of them while they shone, and each time it took a very coarse spectrum. Those came out this month. So I ran the [same frozen program](types.md) on 1,061 such entries of 2014 to 2019, one time.

**Result: 278 of them get a type: 172 type Ia, 76 type II, 30 type Ib or Ic.** For most of the others the light is too weak, or two types fit equally well.

**I did not discover any of these explosions.** The people who did stand in the list. What is new here is what kind of explosion it was and how far away.

## 127 of them are official now

On 28 December 2026 I sent 127 of these types to the register, with Brandon Lang as the reporter, and the register accepted all of them: 91 type Ia and 36 type II. Those entries changed their name from "AT" to "SN". The report says how the type was found and that an AI did the work. **The discoverers stay the discoverers.** Only the type is new.

Not sent: every type Ib or Ic, everything with a doubt, everything that already had a type in the register, and 15 more that I held back after looking at them one by one. The column `official_type_reported` in the [table](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/register_types.csv) shows which ones went in.

## Does it hold up?

![Distances and true brightness](register_types.png)

**1. The galaxies agree.** The program does not know which galaxy an explosion is in. For 121 of its answers other astronomers have measured the distance of the galaxy. **119 of the 121 agree** (redshift within 0.02, the limit I had set before; I needed 90%). When I shuffle the galaxies, not one of 10,000 tries comes close (best: 98 of 121).

**2. The brightness fits the type.** The program only looks at the shape of the spectrum, never at how bright it is. Yet its type Ia come out about 5 times as bright as its type II, as they should (absolute magnitude -18.7 against -17.1).

**3. Others agree, mostly.** For 24 answers I found a type somewhere else afterwards, mainly in the [Open Supernova Catalog](https://github.com/astrocatalogs/supernovae). 22 of the 24 fit (92%, I needed 90%, so this was close). One is plainly wrong: **2016N is a type II, my program says Ib or Ic.** The other, 2016dpd, has two different types in the catalog itself.

**4. The Gaia team's own guesses agree.** At the time, the Gaia alerts team ran a quick program of its own on these spectra (GS-TEC, [Blagorodnova and others 2014](https://ui.adsabs.harvard.edu/abs/2014MNRAS.442..327B/abstract)) and wrote the guess into the comment on [their alerts page](https://gsaweb.ast.cam.ac.uk/alerts/alertsindex). I found that only after my run. 67 of the 278 have such a guess. Where both say Ia or II, 60 of 64 are the same. **So for these 67 the Gaia team was first with an idea of the type.**

## What went wrong

- **Six answers were impossible, and only a check I had not planned caught them.** At the distance the program gave, they would be brighter than any normal supernova. The brightest, 2017chp, is probably a flaring star in our own galaxy, as the Gaia team had already suspected. They are taken out.
- One more (2017fzo) was on a list of possible flaring stars and has no galaxy. Taken out.
- Three type Ia look too faint for their type (2018gfd, 2019cch, 2016ggt). They stay in the list with a mark.
- 19 answers lie within 1.5 arcseconds of a galaxy's centre, where an [earlier test](types.md) showed that the program can be fooled. 5 have a redshift below 0.004, three of them are known novae. In 2 the galaxy disagrees. All left out, by rules I had written before the run.

All 33 that I took out are at the end of the [table](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/register_types.csv), each with the reason.

## What is new, and what is not

- 24 of the 278 already had a type somewhere, though not in the register. 2016jbu even has several papers ([Kilpatrick and others 2018](https://ui.adsabs.harvard.edu/abs/2018MNRAS.473.4805K/abstract), [Brennan and others 2022](https://arxiv.org/abs/2102.09572)).
- 67 have the Gaia team's quick guess.
- **For the other 194 I found no type anywhere.** I looked in the register, the Open Supernova Catalog, the Gaia alerts page, the ZTF Bright Transient Survey and David Bishop's [supernova list](https://www.rochesterastronomy.org/supernova.html). I could not search every paper.
- **For 165 of them no measured distance of a galaxy is in NED.** The explosion itself now gives one, good to about 0.006 in redshift.

## What it cannot do

- In the exam about 3 in 100 types were wrong. Type Ib or Ic is the weak spot: take those 30 with care.
- It cannot tell the finer kinds (IIn, IIP, 91bg and so on).
- The spectra are coarse. For one single object a real spectrum of its galaxy is better than all of this.

## Who found them

A. Delgado (166), J. Tonry (34), Deepnil Ray (23), K. C. Chambers (11), K. Z. Stanek (9), Noel McDermott (4), Stuart Parker (4), Simonluca Landi (3), David Young (3), M. Kasliwal (2), R. Gagliano (2), N. Castro (2) and others. The name is the first one in the register's list of reporters; the surveys behind them are mostly Gaia, ATLAS, ASAS-SN, Pan-STARRS and MASTER.

The rules, the program and all checks: [code_types](code_types) (T3_rules.md). More columns: [register_types.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/register_types.csv). Spectra: ESA/Gaia/DPAC, Gaia DR4. Galaxy distances: NED. Dust: Schlafly and Finkbeiner 2011 through IRSA.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

## The list

Distance in million light-years, from the measured galaxy where there is one, otherwise from the explosion itself.

| Name | Found | Type | Redshift from the explosion | Galaxy, measured | Million light-years | Galaxy | Reported by | Notes |
|---|---|---|---|---|---|---|---|---|
| 2014im | 2014-10-28 | II | 0.053 | - | 710 | - | Deepnil Ray |  |
| 2014is | 2014-12-18 | Ib/c | 0.016 | - | 220 | WISEA J000308.51-144006.0 | Deepnil Ray |  |
| 2014iu | 2014-12-23 | Ib/c | 0.020 | 0.01577 | 220 | WISEA J115154.55-100643.6 | Deepnil Ray |  |
| 2015gh | 2015-12-29 | Ia | 0.008 | - | 110 | CGMW 5-03911 | Noel McDermott | official now |
| 2015gk | 2015-08-25 | Ia | 0.016 | 0.01826 | 250 | CGCG 330-028 | Noel McDermott | official now |
| 2015gm | 2015-09-04 | Ia | 0.016 | - | 220 | - | Noel McDermott | official now |
| 2015hf | 2015-10-31 | Ia | 0.037 | 0.04777 | 640 | LCRS B001733.1-393622 | Deepnil Ray |  |
| 2015hk | 2015-07-07 | II | 0.012 | - | 170 | - | Deepnil Ray | official now |
| 2015hl | 2015-09-04 | II | 0.020 | 0.02278 | 310 | WISEA J165318.31-042739.9 | Deepnil Ray | official now |
| 2015hp | 2015-12-19 | II | 0.020 | - | 280 | WISEA J064152.59-425645.9 | Simonluca Landi |  |
| 2015hr | 2015-10-14 | II | 0.024 | 0.02738 | 370 | ESO 553-024 | Simonluca Landi | official now |
| 2015ht | 2015-11-01 | II | 0.028 | - | 380 | WISEA J221701.16-340649.9 | Simonluca Landi | official now |
| 2015ia | 2015-01-15 | Ia | 0.041 | - | 560 | WISEA J192633.27-701226.9 | Deepnil Ray | official now |
| 2015ii | 2015-03-23 | II | 0.012 | 0.01533 | 210 | DESI J066.9095-03.8246 | Deepnil Ray | official now |
| 2015in | 2015-07-16 | Ia | 0.028 | - | 380 | - | Deepnil Ray | official now |
| 2015ip | 2015-05-29 | II | 0.008 | - | 110 | WISEA J061118.50-144247.0 | Deepnil Ray | official now |
| 2015is | 2015-12-06 | Ia | 0.041 | - | 560 | WISEA J212600.90-223725.9 | Deepnil Ray |  |
| 2015iu | 2015-09-04 | Ib/c | 0.037 | - | 500 | UGC 09088 | Deepnil Ray |  |
| 2015iw | 2015-11-02 | Ia | 0.033 | 0.03588 | 490 | WISEA J132928.97+333951.8 | Deepnil Ray | official now |
| 2015ix | 2015-05-03 | Ia | 0.033 | - | 450 | WISEA J232621.14+203250.3 | Deepnil Ray |  |
| 2015iy | 2015-04-23 | II | 0.012 | 0.01525 | 210 | WISEA J100622.19-264956.7 | Deepnil Ray | official now |
| 2015jv | 2015-01-04 | Ib/c | 0.028 | 0.0312 | 430 | FGCE 1193 | Deepnil Ray |  |
| 2016N | 2016-01-15 | Ib/c | 0.012 | 0.01502 | 210 | CGCG 328-018 | G. Masi (Virtual Telescope Project and others | found wrong by others; type known: II (OSC); II (Rochester list) |
| 2016aau | 2016-01-30 | II | 0.020 | 0.02256 | 310 | KUG 1612+312 | David Young |  |
| 2016aoz | 2016-02-19 | Ia | 0.033 | - | 450 | WISEA J091519.01+755415.7 | K. C. Chambers and others | type known: Ia (OSC); Ia (Rochester list) |
| 2016aqs | 2016-02-27 | Ia | 0.020 | - | 280 | WISEA J063408.22-251121.5 | Michel Dennefeld | type known: Ia (OSC); Ia (Rochester list); SN Ia (GSA); Gaia team at the time: SN Ia |
| 2016bfa | 2016-03-02 | Ia | 0.045 | 0.04663 | 630 | WISEA J145801.26+632733.4 | J. Tonry and others |  |
| 2016bmg | 2016-04-13 | II | 0.012 | - | 170 | ESO 013-002 | Stuart Parker |  |
| 2016cdm | 2016-04-26 | Ia | 0.037 | - | 500 | - | K. C. Chambers and others |  |
| 2016cqk | 2016-06-04 | II | 0.012 | 0.0152 | 210 | IC 0245 | Stuart Parker | type known: II P (OSC); IIP (Rochester list) |
| 2016cyr | 2016-06-29 | II | 0.028 | - | 380 | SDSS J170627.57+213249.7 | Hanjie Tan and others | type known: II P (OSC); IIP (Rochester list); SN II (GSA); Gaia team at the time: SN II |
| 2016dbm | 2016-01-16 | II | 0.058 | - | 780 | - | A. Delgado and others | type known: IIn (OSC); IIn (Rochester list); SN IIn (GSA) |
| 2016doz | 2016-01-26 | Ia | 0.028 | - | 380 | WISEA J223535.30-701642.5 | A. Delgado and others |  |
| 2016dpd | 2016-01-25 | II | 0.020 | - | 280 | - | A. Delgado and others | type known: II P (OSC); IIP (Rochester list); Ia (OSC); SN IIP (GSA) |
| 2016dpi | 2016-01-30 | Ia | 0.037 | 0.04794 | 650 | ESO 194-028 | A. Delgado and others | Gaia team at the time: SN Ia |
| 2016dps | 2016-01-20 | Ia | 0.020 | - | 280 | - | A. Delgado and others | official now |
| 2016dri | 2016-02-15 | II | 0.012 | - | 170 | - | A. Delgado and others | type known: II (OSC); II (Rochester list); SN II (GSA) |
| 2016duz | 2016-03-23 | II | 0.008 | 0.01889 | 260 | ESO 005237-6333.4 | A. Delgado and others | official now |
| 2016dwq | 2016-04-11 | Ia | 0.053 | 0.04319 | 580 | LCRS B030342.5-411826 | A. Delgado and others | Gaia team at the time: SN Ia |
| 2016ebc | 2016-05-19 | II | 0.058 | - | 780 | WISEA J005526.95-221847.4 | A. Delgado and others | Gaia team at the time: SN IIn |
| 2016ebm | 2016-05-16 | Ia | 0.020 | - | 280 | - | A. Delgado and others | official now |
| 2016eby | 2016-05-28 | Ia | 0.049 | - | 660 | - | A. Delgado and others |  |
| 2016ecp | 2016-05-31 | Ib/c | 0.028 | - | 380 | - | A. Delgado and others |  |
| 2016eds | 2016-06-24 | Ia | 0.053 | - | 710 | WISEA J220411.95-524512.9 | A. Delgado and others | official now |
| 2016edt | 2016-06-22 | Ia | 0.024 | 0.02809 | 380 | UGC 05919 | A. Delgado and others | official now |
| 2016efl | 2016-07-13 | II | 0.041 | 0.04006 | 540 | IC 5230 | A. Delgado and others | Gaia team at the time: SN IIn |
| 2016eld | 2016-07-27 | Ib/c | 0.033 | - | 450 | WISEA J172112.08+015917.7 | A. Delgado and others | type known: Ic (OSC); Ic (Rochester list); SN Ia (GSA) |
| 2016emo | 2016-08-01 | II | 0.020 | 0.0178 | 250 | SN 2016emo HOST | M. Kasliwal and others |  |
| 2016etb | 2016-08-04 | II | 0.008 | 0.01053 | 150 | CGMW 5-04913 | A. Delgado and others | official now |
| 2016ezz | 2016-08-10 | Ia | 0.045 | - | 610 | - | K. C. Chambers and others |  |
| 2016fcb | 2016-08-12 | Ia | 0.033 | 0.03022 | 410 | WISEA J101150.10-315609.1 | A. Delgado and others | official now |
| 2016fdy | 2016-08-18 | II | 0.028 | - | 380 | - | A. Delgado and others |  |
| 2016fsi | 2016-08-19 | II | 0.033 | - | 450 | SDSS J134733.56+025318.3 | A. Delgado and others |  |
| 2016fsw | 2016-09-02 | II | 0.028 | - | 380 | GALEXASC J212355.73-815454.8 | A. Delgado and others | Gaia team at the time: SN II-P; official now |
| 2016gga | 2016-09-09 | II | 0.028 | - | 380 | WISEA J211923.08-610048.7 | A. Delgado and others | official now |
| 2016ggt | 2016-09-11 | Ia | 0.008 | - | 110 | WISEA J181744.09-424422.7 | A. Delgado and others | too faint for type Ia; Gaia team at the time: SN Ia |
| 2016gif | 2016-09-15 | Ia | 0.070 | - | 930 | WISEA J214534.65-460805.6 | A. Delgado and others |  |
| 2016gka | 2016-09-20 | Ia | 0.049 | - | 660 | - | A. Delgado and others | Gaia team at the time: SN Ia |
| 2016gkb | 2016-09-19 | II | 0.016 | - | 220 | CGCG 111-037 | A. Delgado and others |  |
| 2016gkz | 2016-09-21 | Ia | 0.020 | 0.02188 | 300 | IC 2530 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2016gyq | 2016-10-06 | Ia | 0.033 | 0.03579 | 490 | WISEA J213331.19-203135.9 | A. Delgado and others | official now |
| 2016hgg | 2016-09-25 | Ia | 0.053 | - | 710 | - | A. Delgado and others |  |
| 2016hkr | 2016-10-25 | Ia | 0.020 | - | 280 | - | R. Gagliano and others | Gaia team at the time: SN Ia; official now |
| 2016hkx | 2016-10-25 | Ia | 0.041 | - | 560 | SDSS J171459.36+290921.3 | R. Gagliano and others | Gaia team at the time: SN Ia; official now |
| 2016hlh | 2016-10-25 | Ia | 0.041 | - | 560 | - | J. Tonry and others |  |
| 2016hpf | 2016-10-07 | Ia | 0.020 | - | 280 | WISEA J235203.50+713350.1 | A. Delgado and others |  |
| 2016hpv | 2016-10-30 | Ia | 0.016 | 0.02207 | 300 | NGC 6314 | Jaroslaw Grzegorzek | Gaia team at the time: SN Ia; official now |
| 2016hwx | 2016-10-30 | Ib/c | 0.016 | 0.01851 | 260 | UGC 10454 | A. Delgado and others |  |
| 2016idx | 2016-11-13 | II | 0.016 | - | 220 | - | K. C. Chambers and others |  |
| 2016ief | 2016-11-14 | Ia | 0.049 | 0.0541 | 730 | 2MASX J10205374+1917301 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2016ifo | 2016-11-16 | Ib/c | 0.033 | - | 450 | WISEA J181235.10+181558.2 | A. Delgado and others |  |
| 2016ihg | 2016-11-17 | Ib/c | 0.028 | 0.02244 | 310 | WISEA J100513.12+040948.4 | A. Delgado and others |  |
| 2016ihv | 2016-11-18 | Ib/c | 0.016 | - | 220 | WISEA J182702.79+231945.7 | A. Delgado and others | Gaia team at the time: SN Ia |
| 2016iia | 2016-11-19 | II | 0.020 | - | 280 | - | A. Delgado and others |  |
| 2016iqi | 2016-11-29 | Ia | 0.045 | 0.04514 | 610 | WISEA J125027.99-224024.4 | A. Delgado and others | official now |
| 2016isr | 2016-11-30 | Ia | 0.033 | 0.03634 | 490 | WISEA J182804.00+654451.1 | A. Delgado and others | official now |
| 2016isw | 2016-12-01 | II | 0.028 | 0.02561 | 350 | ESO 380-043 | A. Delgado and others | official now |
| 2016itv | 2016-12-05 | II | 0.024 | 0.03025 | 410 | 2MASX J13321349-2237426 | A. Delgado and others | official now |
| 2016iua | 2016-11-19 | Ia | 0.058 | - | 780 | - | A. Delgado and others | official now |
| 2016iwj | 2016-11-28 | Ib/c | 0.037 | - | 500 | - | A. Delgado and others |  |
| 2016iys | 2016-11-24 | II | 0.012 | 0.0118 | 160 | ESO 570-002 | A. Delgado and others | official now |
| 2016izr | 2016-11-28 | II | 0.008 | - | 110 | WISEA J105105.72-422850.7 | A. Delgado and others |  |
| 2016jbn | 2016-11-29 | Ia | 0.037 | - | 500 | - | A. Delgado and others | official now |
| 2016jbo | 2016-12-11 | Ia | 0.062 | - | 830 | WISEA J214122.76-661754.9 | A. Delgado and others |  |
| 2016jbu | 2016-12-01 | II | 0.008 | - | 110 | WISEA J073625.09-693250.2 | A. Delgado and others | type known: interacting transient with hydrogen (Kilpatrick and others 2018; Brennan and others 2022) |
| 2016jiy | 2016-01-13 | II | 0.028 | 0.02081 | 290 | IC 2392 | Ine Theunissen | official now |
| 2016jlv | 2016-11-17 | Ia | 0.033 | 0.03168 | 430 | IC 0905 | Noel McDermott | official now |
| 2016jni | 2016-09-26 | Ia | 0.037 | - | 500 | - | Deepnil Ray |  |
| 2016jnl | 2016-03-24 | II | 0.033 | - | 450 | - | Deepnil Ray |  |
| 2016jno | 2016-02-16 | II | 0.028 | - | 380 | WISEA J064547.26-643136.6 | Deepnil Ray |  |
| 2016jnp | 2016-09-07 | Ia | 0.049 | 0.05276 | 710 | 2MASX J11401918+5801224 | Deepnil Ray | official now |
| 2016jok | 2016-05-20 | Ib/c | 0.016 | - | 220 | - | Deepnil Ray |  |
| 2016uy | 2016-01-18 | Ia | 0.049 | - | 660 | SDSS J124340.93-000500.2 | David Young |  |
| 2016vs | 2016-01-20 | Ia | 0.049 | - | 660 | - | David Young | official now |
| 2017aoa | 2017-02-03 | II | 0.008 | 0.01624 | 220 | ESO 183-006 | A. Delgado and others | official now |
| 2017apb | 2017-02-04 | Ia | 0.083 | - | 1090 | WISEA J202844.17-700154.5 | A. Delgado and others | Gaia team at the time: SN Ia |
| 2017atm | 2017-02-06 | Ia | 0.053 | - | 710 | WISEA J021002.09-615002.0 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2017ato | 2017-02-05 | Ia | 0.045 | 0.04311 | 580 | WISEA J215045.56-684616.1 | A. Delgado and others | official now |
| 2017atp | 2017-02-05 | II | 0.016 | 0.01477 | 200 | ESO 142-052 | A. Delgado and others | Gaia team at the time: SN IIp; official now |
| 2017aty | 2017-02-11 | Ia | 0.028 | - | 380 | WISEA J041502.57-535439.9 | A. Möller and others | official now |
| 2017ayi | 2017-02-19 | Ia | 0.028 | 0.03088 | 420 | WISEA J043019.10-181922.5 | J. Tonry and others | official now |
| 2017bef | 2017-02-15 | Ia | 0.053 | - | 710 | WISEA J003406.19-422846.8 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2017bue | 2017-03-02 | Ia | 0.028 | - | 380 | - | M. Kasliwal and others |  |
| 2017cfy | 2017-03-13 | Ib/c | 0.016 | 0.01766 | 240 | ESO 316-047 | A. Delgado and others |  |
| 2017cgg | 2017-03-18 | Ia | 0.041 | 0.04035 | 550 | MCG +07-18-006 | J. Tonry and others | official now |
| 2017cgr | 2017-03-13 | Ia | 0.033 | 0.03058 | 420 | WISEA J083257.29-035129.5 | K. C. Chambers and others | type known: Ia (OSC); Ia (Rochester list); SN Ia (GSA); Gaia team at the time: SN Ia |
| 2017chg | 2017-03-06 | Ia | 0.028 | 0.02536 | 350 | 2MFGC 15209 | J. Tonry and others | Gaia team at the time: SN Ia; official now |
| 2017chm | 2017-03-16 | Ia | 0.033 | - | 450 | - | A. Delgado and others |  |
| 2017cil | 2017-03-05 | Ib/c | 0.028 | 0.03373 | 460 | 2MASS J15384900+2435436 | J. Tonry and others |  |
| 2017cit | 2017-03-22 | Ib/c | 0.033 | 0.02716 | 370 | SDSS J153938.37+462731.3 | J. Tonry and others |  |
| 2017cnc | 2017-03-21 | Ia | 0.045 | - | 610 | WISEA J065028.17+384618.8 | A. Delgado and others | Gaia team at the time: SN Ia |
| 2017cop | 2017-03-25 | Ia | 0.028 | - | 380 | NPM1G +14.0513 | A. Delgado and others | type known: Ia (OSC); Ia (Rochester list); SN Ia (GSA); Gaia team at the time: SN Ia |
| 2017csf | 2017-03-31 | Ia | 0.049 | 0.04964 | 670 | WISEA J214349.44-080426.6 | A. Delgado and others | official now |
| 2017cvr | 2017-02-27 | Ia | 0.033 | - | 450 | - | A. Delgado and others | official now |
| 2017cwz | 2017-04-07 | Ia | 0.045 | 0.04539 | 610 | 2MASX J16000414+3543088 | J. Tonry and others | Gaia team at the time: SN Ia; official now |
| 2017cxp | 2017-04-06 | Ia | 0.053 | 0.04352 | 590 | SDSS J144850.44+574615.0 | A. Delgado and others | Gaia team at the time: SN Ia |
| 2017cxv | 2017-04-07 | Ia | 0.033 | 0.03681 | 500 | FGC 1361 | A. Delgado and others | official now |
| 2017czb | 2017-04-11 | Ia | 0.041 | 0.03721 | 510 | LCRS B012446.3-382546 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2017daj | 2017-03-22 | II | 0.012 | - | 170 | SDSS J161149.47+603503.7 | J. Tonry and others | official now |
| 2017dgv | 2017-04-01 | Ia | 0.033 | 0.03442 | 470 | WISEA J231428.42-585508.1 | A. Delgado and others | official now |
| 2017diq | 2017-04-26 | Ia | 0.028 | 0.02914 | 400 | WISEA J124107.41+434630.9 | J. Tonry and others |  |
| 2017eaa | 2017-05-10 | Ia | 0.041 | - | 560 | KUG 1125+272 | K. C. Chambers and others | type known: Ia (OSC); Ia (Rochester list); SN Ia (GSA) |
| 2017ebb | 2017-04-10 | Ia | 0.045 | - | 610 | - | A. Delgado and others |  |
| 2017ebn | 2017-05-11 | Ia | 0.028 | 0.02902 | 400 | WISEA J102706.58+083835.6 | J. Tonry and others |  |
| 2017edj | 2017-05-18 | Ia | 0.028 | 0.03056 | 420 | MCG +08-23-086 | J. Tonry and others | type known: Ia (OSC); Ia (Rochester list); SN Ia (GSA) |
| 2017edw | 2017-05-19 | Ia | 0.041 | 0.0429 | 580 | WISEA J105204.38+113539.1 | J. Tonry and others | type known: Ia (OSC); Ia (Rochester list); SN Ia (GSA); Gaia team at the time: SN Ia |
| 2017eem | 2017-05-19 | Ia | 0.058 | - | 780 | WISEA J103648.06-092736.0 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2017efr | 2017-04-13 | II | 0.020 | - | 280 | WISEA J223112.19-260056.4 | A. Delgado and others |  |
| 2017efs | 2017-05-21 | Ia | 0.066 | 0.06163 | 820 | WISEA J115104.55+432501.0 | J. Tonry and others | Gaia team at the time: SN Ia; official now |
| 2017efy | 2017-05-22 | Ib/c | 0.012 | - | 170 | ESDO F409-15 | A. Delgado and others | Gaia team at the time: SN II |
| 2017eip | 2017-05-26 | Ia | 0.020 | - | 280 | SDSS J115131.21+152727.5 | K. Z. Stanek and others | type known: Ia (OSC); Ia (Rochester list) |
| 2017eis | 2017-05-25 | Ia | 0.037 | - | 500 | - | A. Delgado and others | official now |
| 2017eks | 2017-05-28 | Ia | 0.058 | - | 780 | WISEA J004013.46-064646.5 | A. Delgado and others |  |
| 2017eln | 2017-05-30 | Ia | 0.053 | 0.05055 | 680 | 2MASX J01040081-0019173 | A. Delgado and others | official now |
| 2017elz | 2017-06-02 | Ib/c | 0.020 | - | 280 | WISEA J132547.23-212213.6 | A. Delgado and others |  |
| 2017eoc | 2017-06-08 | II | 0.016 | - | 220 | - | Stuart Parker | official now |
| 2017epv | 2017-05-13 | Ia | 0.024 | 0.02059 | 280 | 2MASX J10402884-4608494 | A. Delgado and others | official now |
| 2017erv | 2017-06-13 | Ia | 0.012 | 0.01704 | 240 | AM 1904-844 | K. Z. Stanek and others | type known: Ia (OSC); Ia (Rochester list); SN Ia (GSA) |
| 2017ett | 2017-06-07 | II | 0.045 | - | 610 | - | K. C. Chambers and others |  |
| 2017evk | 2017-06-18 | II | 0.024 | 0.02402 | 330 | ESO 489-047 | A. Delgado and others |  |
| 2017evl | 2017-06-19 | Ia | 0.045 | 0.0435 | 590 | 2MASX J02343785-0853042 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2017ewl | 2017-06-17 | II | 0.033 | 0.02664 | 370 | KUG 1804+665 | J. Tonry and others |  |
| 2017ewp | 2017-06-22 | II | 0.008 | 0.0101 | 140 | WISEA J131001.57-420938.2 | J. Tonry and others | official now |
| 2017ewt | 2017-06-20 | II | 0.012 | 0.01441 | 200 | IC 2103 | Stuart Parker | Gaia team at the time: SN II; official now |
| 2017fcv | 2017-07-03 | Ia | 0.066 | - | 880 | WISEA J000005.69-481000.4 | A. Delgado and others | official now |
| 2017fgs | 2017-07-10 | Ia | 0.049 | - | 660 | WISEA J033826.99-860018.1 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2017fmd | 2017-07-12 | Ia | 0.033 | - | 450 | WISEA J092408.13+792420.6 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2017fmw | 2017-07-11 | Ib/c | 0.024 | - | 330 | SDSSCGB 37549.03 | J. Tonry and others |  |
| 2017fmx | 2017-07-15 | Ia | 0.058 | 0.05927 | 790 | WISEA J143705.13+080321.8 | J. Tonry and others | official now |
| 2017fok | 2017-07-15 | Ia | 0.041 | - | 560 | - | A. Delgado and others | Gaia team at the time: SN |
| 2017fpl | 2017-07-18 | Ia | 0.041 | - | 560 | - | A. Delgado and others | Gaia team at the time: SN II |
| 2017fpq | 2017-07-19 | Ia | 0.033 | 0.03921 | 530 | WISEA J192311.31-695752.6 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2017fpu | 2017-07-20 | II | 0.020 | 0.02328 | 320 | MRK 0097 | A. Delgado and others | Gaia team at the time: SN IIp; official now |
| 2017fqh | 2017-07-23 | Ia | 0.053 | 0.05376 | 720 | WISEA J024259.59-100728.8 | J. Brimacombe and others | type known: Ia (OSC); Ia (Rochester list) |
| 2017fqp | 2017-07-23 | Ia | 0.028 | 0.02106 | 290 | IC 3022 | A. Delgado and others |  |
| 2017fri | 2017-07-18 | Ia | 0.028 | - | 380 | SDSS J144754.16+134156.0 | J. Tonry and others |  |
| 2017frx | 2017-07-24 | Ia | 0.070 | 0.06893 | 920 | AM 0018-412 | A. Delgado and others | Gaia team at the time: SN Ia |
| 2017fuu | 2017-07-27 | Ib/c | 0.028 | 0.02383 | 330 | NGC 4963 | A. Delgado and others |  |
| 2017fwc | 2017-07-30 | Ia | 0.024 | - | 330 | - | J. Tonry and others | official now |
| 2017fye | 2017-07-30 | Ia | 0.041 | - | 560 | - | K. C. Chambers and others | Gaia team at the time: SN Ia; official now |
| 2017fzx | 2017-08-05 | Ia | 0.041 | - | 560 | APMUKS(BJ) B045407.42-225349.6 | A. Delgado and others |  |
| 2017gif | 2017-08-20 | Ia | 0.028 | - | 380 | - | A. Delgado and others | official now |
| 2017glf | 2017-08-27 | Ia | 0.028 | - | 380 | - | A. Delgado and others | official now |
| 2017gll | 2017-08-23 | Ia | 0.028 | 0.02587 | 350 | ESO 318-008 | A. Delgado and others | official now |
| 2017gmy | 2017-08-08 | Ia | 0.028 | - | 380 | - | A. Delgado and others |  |
| 2017gpn | 2017-09-06 | Ib/c | 0.008 | - | 110 | - | Massimo Caimmi | type known: IIb (OSC); IIb (Rochester list) |
| 2017gpy | 2017-09-04 | Ib/c | 0.008 | 0.02523 | 350 | CGCG 047-056 | A. Delgado and others |  |
| 2017grz | 2017-09-10 | Ia | 0.058 | - | 780 | - | A. Delgado and others | official now |
| 2017gyz | 2017-09-23 | Ia | 0.041 | - | 560 | WISEA J000541.91-494759.6 | A. Delgado and others | official now |
| 2017gzd | 2017-09-23 | Ia | 0.045 | - | 610 | - | A. Delgado and others |  |
| 2017gzh | 2017-09-24 | II | 0.020 | 0.01622 | 220 | WISEA J100642.47+511623.7 | A. Delgado and others | official now |
| 2017hak | 2017-09-29 | Ib/c | 0.016 | 0.02005 | 280 | WISEA J115021.62+422608.4 | A. Delgado and others |  |
| 2017hat | 2017-10-01 | II | 0.016 | 0.02046 | 280 | UGC 07020 | A. Delgado and others | official now |
| 2017hbs | 2017-10-03 | Ia | 0.024 | 0.02492 | 340 | WISEA J111509.91+363505.0 | A. Delgado and others | official now |
| 2017hdb | 2017-09-21 | Ia | 0.037 | - | 500 | WISEA J051313.85-294022.7 | J. Tonry and others |  |
| 2017hir | 2017-10-12 | Ia | 0.041 | - | 560 | AM 0412-660 | A. Delgado and others |  |
| 2017hqd | 2017-09-23 | Ia | 0.012 | 0.01538 | 210 | WISEA J192948.67+354054.9 | J. Tonry and others | Gaia team at the time: SN Ia; official now |
| 2017hvk | 2017-10-18 | Ia | 0.028 | 0.02103 | 290 | ESO 214-011 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2017hvr | 2017-10-28 | Ia | 0.033 | 0.03068 | 420 | CGCG 385-105 | J. Tonry and others | type known: Ia (OSC); Ia (Rochester list); SN Ia (GSA) |
| 2017hyg | 2017-10-29 | Ia | 0.037 | 0.03432 | 470 | WISEA J170045.07+274939.0 | J. Tonry and others | Gaia team at the time: SN Ia; official now |
| 2017hzm | 2017-10-10 | Ia | 0.033 | 0.03468 | 470 | WISEA J061607.85-511625.3 | A. Delgado and others | Gaia team at the time: SN Ia |
| 2017ifq | 2017-11-14 | Ia | 0.062 | - | 830 | APMUKS(BJ) B213219.73-650527.9 | A. Delgado and others | Gaia team at the time: SN IIn |
| 2017igs | 2017-11-17 | Ia | 0.028 | - | 380 | ESO 365-011 | B. Nicholls and others | official now |
| 2017ihn | 2017-11-16 | Ia | 0.033 | 0.04052 | 550 | WISEA J101202.60+553341.7 | A. Delgado and others | Gaia team at the time: SN IIn |
| 2017iim | 2017-11-20 | Ib/c | 0.012 | 0.01262 | 170 | IC 5024 | K. Z. Stanek and others |  |
| 2017ina | 2017-11-25 | Ia | 0.028 | - | 380 | 2MASXi J1807172+153337 | A. Delgado and others |  |
| 2017inf | 2017-11-24 | Ia | 0.058 | 0.07222 | 960 | WISEA J120947.35+303238.7 | A. Delgado and others | Gaia team at the time: SN Ia |
| 2017iri | 2017-11-18 | Ia | 0.045 | - | 610 | WISEA J050359.66-233923.2 | A. Delgado and others | Gaia team at the time: SN Ia |
| 2017iss | 2017-12-04 | Ia | 0.053 | - | 710 | - | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2017iwf | 2017-12-08 | Ia | 0.028 | - | 380 | - | A. Delgado and others | official now |
| 2017iwu | 2017-12-12 | Ia | 0.058 | - | 780 | - | A. Delgado and others | Gaia team at the time: SN Ia |
| 2017jay | 2017-12-17 | II | 0.020 | - | 280 | - | A. Delgado and others |  |
| 2017jn | 2017-01-14 | Ib/c | 0.016 | - | 220 | WISEA J162913.48+113916.1 | A. Delgado and others |  |
| 2017jyb | 2017-12-16 | Ib/c | 0.016 | - | 220 | - | A. Delgado and others |  |
| 2017kkl | 2017-07-12 | II | 0.012 | - | 170 | - | Deepnil Ray |  |
| 2017kkn | 2017-10-18 | Ia | 0.062 | - | 830 | WISEA J223027.60-632515.9 | Deepnil Ray |  |
| 2017ma | 2017-01-18 | Ia | 0.037 | - | 500 | 2MASX J17550793+1248556 | A. Delgado and others |  |
| 2017mx | 2017-01-21 | Ia | 0.037 | - | 500 | - | A. Delgado and others |  |
| 2017ot | 2017-01-22 | Ia | 0.045 | - | 610 | - | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2017ox | 2017-01-24 | Ia | 0.037 | - | 500 | - | J. Tonry and others | official now |
| 2017po | 2017-01-26 | Ia | 0.033 | 0.03183 | 430 | CGCG 223-033 NED01 | K. Z. Stanek and others | type known: Ia (OSC); Ia (Rochester list); SN Ia (GSA); Gaia team at the time: SN Ia |
| 2017yh | 2017-01-30 | Ia | 0.020 | 0.0204 | 280 | IC 1269 | K. Z. Stanek and others | type known: Ia (OSC); Ia (Rochester list); SN Ia (GSA); Gaia team at the time: SN Ia |
| 2017ym | 2017-01-26 | II | 0.008 | 0.01631 | 230 | IC 4280 | J. Tonry and others |  |
| 2018abx | 2018-03-06 | Ia | 0.041 | - | 560 | LCRS B042459.1-392004 | J. Tonry and others | Gaia team at the time: SN Ia; official now |
| 2018agd | 2018-03-13 | Ia | 0.075 | - | 990 | - | A. Delgado and others | Gaia team at the time: SN Ia |
| 2018agp | 2018-03-06 | Ia | 0.033 | 0.03204 | 440 | 2MFGC 03557 | J. Tonry and others |  |
| 2018ahn | 2018-03-17 | Ia | 0.024 | - | 330 | WISEA J082407.43+571706.8 | J. Tonry and others | Gaia team at the time: SN Ia; official now |
| 2018ana | 2018-03-26 | II | 0.012 | - | 170 | UGC 11954 | A. Delgado and others | official now |
| 2018anz | 2018-03-28 | Ia | 0.053 | 0.04808 | 650 | WISEA J081727.81-150134.1 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2018aqq | 2018-04-02 | Ia | 0.045 | - | 610 | WISEA J095637.98-262218.1 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2018asp | 2018-04-06 | Ia | 0.041 | - | 560 | - | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2018avi | 2018-04-14 | Ia | 0.062 | - | 830 | WISEA J233805.03-432416.6 | A. Delgado and others | official now |
| 2018azy | 2018-04-19 | Ia | 0.024 | - | 330 | WISEA J195249.09+421311.0 | A. Delgado and others | official now |
| 2018bah | 2018-03-30 | II | 0.066 | - | 880 | - | A. Delgado and others |  |
| 2018bbf | 2018-04-21 | Ia | 0.037 | 0.04189 | 570 | ESO 252-020 | A. Delgado and others |  |
| 2018bcl | 2018-04-25 | II | 0.012 | - | 170 | LEDA 2815800 | A. Delgado and others | official now |
| 2018bcz | 2018-04-23 | Ia | 0.053 | - | 710 | - | A. Delgado and others |  |
| 2018bid | 2018-05-06 | Ia | 0.049 | - | 660 | - | J. Tonry and others |  |
| 2018bla | 2018-04-10 | Ia | 0.033 | - | 450 | WISEA J222431.12-790951.1 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2018buu | 2018-05-17 | Ia | 0.049 | - | 660 | - | A. Delgado and others | Gaia team at the time: SN Ia |
| 2018cqd | 2018-06-16 | Ia | 0.041 | - | 560 | WISEA J120539.86-792519.3 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2018csr | 2018-06-18 | II | 0.020 | - | 280 | - | A. Delgado and others | Gaia team at the time: SN IIP; official now |
| 2018ctd | 2018-06-19 | Ia | 0.024 | - | 330 | - | A. Delgado and others | Gaia team at the time: SN II |
| 2018cwv | 2018-06-25 | Ia | 0.037 | 0.0329 | 450 | MCG -03-13-007 | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2018cyl | 2018-06-30 | II | 0.028 | - | 380 | - | A. Delgado and others | official now |
| 2018dgl | 2018-07-05 | Ia | 0.079 | - | 1040 | WISEA J234033.79+401551.9 | K. C. Chambers and others | Gaia team at the time: SN Ia |
| 2018fal | 2018-08-11 | II | 0.016 | - | 220 | WISEA J063127.51+491202.7 | A. Delgado and others |  |
| 2018fmc | 2018-08-21 | Ia | 0.033 | - | 450 | - | A. Delgado and others | official now |
| 2018fqs | 2018-08-29 | Ia | 0.041 | - | 560 | - | A. Delgado and others | official now |
| 2018fuc | 2018-09-05 | Ib/c | 0.012 | 0.01966 | 270 | WISEA J044954.08-415638.4 | K. Z. Stanek and others |  |
| 2018gf | 2018-01-11 | II | 0.012 | - | 170 | - | A. Delgado and others |  |
| 2018gfd | 2018-09-09 | Ia | 0.012 | 0.01495 | 210 | ESO 316-033 | A. Delgado and others | too faint for type Ia |
| 2018gqv | 2018-09-18 | Ia | 0.012 | 0.01437 | 200 | ESO 171-004 | A. Delgado and others | official now |
| 2018gqw | 2018-09-05 | Ia | 0.016 | 0.01667 | 230 | ESO 269-014 | A. Delgado and others | official now |
| 2018gwq | 2018-08-29 | Ib/c | 0.008 | 0.01568 | 220 | UGC 03046 | A. Delgado and others |  |
| 2018gxn | 2018-09-28 | II | 0.016 | 0.01633 | 230 | ESO 554-019 | J. Tonry and others | official now |
| 2018hal | 2018-10-01 | II | 0.020 | - | 280 | - | J. Tonry and others |  |
| 2018hic | 2018-10-10 | Ia | 0.045 | - | 610 | - | A. Delgado and others |  |
| 2018hnm | 2018-10-22 | II | 0.012 | - | 170 | SDSS J111043.58+120100.7 | A. Delgado and others | official now |
| 2018hpe | 2018-10-25 | Ia | 0.045 | - | 610 | WISEA J105709.64-040353.1 | A. Delgado and others |  |
| 2018hph | 2018-10-25 | Ia | 0.053 | 0.04812 | 650 | WISEA J102527.28-200151.9 | A. Delgado and others | official now |
| 2018hpo | 2018-10-27 | Ia | 0.012 | - | 170 | - | A. Delgado and others | official now |
| 2018hsk | 2018-11-01 | Ia | 0.024 | 0.02701 | 370 | 6dF J0642387-531423 | P. Vallely and others | official now |
| 2018ilm | 2018-10-30 | Ia | 0.024 | - | 330 | - | A. Delgado and others | official now |
| 2018itt | 2018-11-20 | II | 0.008 | 0.01563 | 220 | IC 4836 | N. Castro and others |  |
| 2018jan | 2018-11-25 | II | 0.045 | - | 610 | WISEA J022007.67-242111.5 | J. Tonry and others |  |
| 2018jdd | 2018-11-25 | Ib/c | 0.024 | - | 330 | - | A. Delgado and others |  |
| 2018jtz | 2018-11-27 | Ia | 0.058 | - | 780 | - | A. Delgado and others |  |
| 2018kad | 2018-12-16 | II | 0.012 | 0.01483 | 200 | WISEA J233312.25-603420.6 | N. Castro and others | official now |
| 2018klz | 2018-12-21 | Ia | 0.037 | 0.03684 | 500 | CGCG 021-072 | A. Delgado and others | official now |
| 2018knk | 2018-12-22 | Ia | 0.049 | 0.04546 | 610 | WISEA J184518.84+495633.3 | A. Delgado and others | official now |
| 2018kwg | 2018-12-25 | Ia | 0.033 | 0.03428 | 470 | WISEA J143823.46-353532.4 | A. Delgado and others | official now |
| 2018kwx | 2018-12-28 | Ia | 0.049 | - | 660 | WISEA J010432.45-543812.3 | K. Z. Stanek and others | official now |
| 2018we | 2018-02-12 | Ia | 0.024 | - | 330 | - | A. Delgado and others | Gaia team at the time: SN Ia; official now |
| 2018zy | 2018-03-02 | II | 0.028 | 0.02773 | 380 | 2MFGC 14570 | J. Tonry and others | official now |
| 2019aaxu | 2019-02-04 | Ia | 0.012 | 0.01257 | 170 | ESO 174-005 | T.Pogrosheva and others | type known: Ia (OSC); Ia (Rochester list) |
| 2019bmr | 2019-02-05 | Ia | 0.062 | - | 830 | WISEA J174135.63+163312.6 | A. Delgado and others |  |
| 2019brv | 2019-02-27 | Ib/c | 0.016 | 0.01738 | 240 | GALEXASC J202328.97-471030.0 | A. Delgado and others |  |
| 2019byt | 2019-03-15 | Ia | 0.041 | - | 560 | - | J. Nordin and others |  |
| 2019cch | 2019-03-20 | Ia | 0.008 | - | 110 | WISEA J030025.88+163336.1 | A. Delgado and others | too faint for type Ia |
| 2019cvo | 2019-04-03 | Ia | 0.016 | - | 220 | WISEA J225240.42+520248.6 | A. Delgado and others | official now |
| 2019cwl | 2019-04-05 | Ia | 0.028 | 0.03009 | 410 | CGCG 548-005 | A. Delgado and others |  |
| 2019dpj | 2019-04-17 | Ia | 0.049 | - | 660 | - | A. Delgado and others | official now |
| 2019eez | 2019-04-27 | II | 0.008 | - | 110 | - | K. Z. Stanek and others | type known: II (OSC); II (Rochester list); SN II (GSA) |
| 2019fna | 2019-05-17 | II | 0.024 | 0.02857 | 390 | AGC 174578 | A. Delgado and others | official now |
| 2019fxv | 2019-05-09 | Ia | 0.062 | - | 830 | - | A. Delgado and others |  |
| 2019gbb | 2019-05-27 | Ia | 0.037 | - | 500 | - | A. Delgado and others |  |
| 2019gdg | 2019-05-28 | II | 0.016 | - | 220 | - | A. Delgado and others |  |
| 2019hm | 2019-01-04 | II | 0.016 | 0.01809 | 250 | UGC 00169 | K. C. Chambers and others | official now |
| 2019hph | 2019-06-14 | II | 0.008 | 0.01124 | 160 | ESO 323-038 | A. Delgado and others |  |
| 2019htn | 2019-06-17 | II | 0.016 | - | 220 | - | A. Delgado and others | official now |
| 2019kxf | 2019-07-07 | II | 0.012 | - | 170 | - | S.T. Hodgkin and others | official now |
| 2019lri | 2019-07-06 | II | 0.008 | - | 110 | - | S.T. Hodgkin and others |  |
| 2019oyo | 2019-08-28 | II | 0.053 | - | 710 | WISEA J143847.51-420241.0 | K. Z. Stanek and others |  |
| 2019plp | 2019-09-05 | Ia | 0.033 | 0.03838 | 520 | WISEA J085959.01+535442.5 | Koichi Itagaki | official now |
| 2019si | 2019-01-11 | Ia | 0.053 | - | 710 | - | A. Delgado and others | official now |
| 2019xkm | 2019-11-28 | II | 0.037 | - | 500 | WISEA J050557.62-211800.5 | K. C. Chambers and others |  |
| 2019xp | 2019-01-17 | Ia | 0.016 | - | 220 | ESO 264-054 | A. Delgado and others |  |
