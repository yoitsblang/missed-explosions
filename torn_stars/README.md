# 29 flares that may be stars torn apart by black holes

In the middle of almost every big galaxy sits a giant black hole. Most of them are asleep. If a star comes too close, the black hole pulls it to pieces. The gas falls in, heats up and shines for months or years, right at the centre of the galaxy. Then it goes dark again. Astronomers call this a tidal disruption event. A bit [more than a hundred](https://arxiv.org/abs/2611.21731) are known from visible light.

This page lists 29 flares that look like that, found in the public data of the Zwicky Transient Facility (ZTF). None of them is in the Transient Name Server, the official register of new lights in the sky (26 December 2026). Twelve of the 29 I could not find on any list. The others stand in published tables of flares, without a class or with a computed guess. Two of them were listed as possible bright supernovae, and one as a black hole that may have switched on. The section "Who was first" says which.

<!-- register -->
**21 of the 29 have official names now** (state: 29 December 2026, 11:00 UT). Brandon Lang reported them to the register on 28 December 2026 as possible flares of galaxy cores. They are the ones found on no other list. See the column `register_name` in [candidates.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/torn_stars/candidates.csv).
<!-- /register -->

Seven more, found the other way round (from their X-rays), are on the page [soft_xrays](../soft_xrays/README.md).

**These are candidates.** To prove a torn star you need a spectrum taken while it shines. Only three of these have one, taken by chance, and those three show a hot glow but cannot settle it alone.

![Visible and infrared light](light_curves_1.jpg)

*The light that was added to the galaxy. Green and red dots: ZTF. Below each: infrared light seen by the NEOWISE satellite. When a flare in a galaxy centre lights up dust around the black hole, the warm dust glows in the infrared, later and longer than the flare itself. The blue dashed line marks the day on which the eROSITA telescope saw X-rays there. Pictures are 20″ wide.*

![Visible light](light_curves_2.jpg)

*Six more, visible light only.*

![Five more](light_curves_3.jpg)

*Added later on 26 December 2026. The last one is in the register, but nobody has explained it.*

## The one that is still on

**ZTF20aapdqlk** (03:07:41.16 +39:10:58.5, in the constellation Perseus) flared in 2020 in a galaxy so faint that it hardly shows on the pictures. It rose in February, was brightest around July (magnitude 19.0), stayed blue and faded within a year. The dust around it lit up to almost five times the normal infrared level.

**And then it did not go out.** Since the middle of 2021 a small, blue rest has been shining there without fading: 14, 13, 13 and 11 microjansky in green light in the four seasons from 2021 to 2024, against −1.5 ± 1 before the flare. The whole spot is now two to three times as bright in red light as on the pictures of 2010 to 2014. I measured the original ZTF photos too. The light sits within about 0.3″ of the flare and is just as strong on the newest public photo I could use, of 19 January 2026.

That is what many torn stars do. When the flash is over, a disc of gas is left around the black hole, and it can glow for ten years or more at almost the same brightness ([van Velzen and others 2019](https://arxiv.org/abs/1809.00003), [Mummery and others 2024](https://arxiv.org/abs/2308.08255)). An ordinary supernova cannot do this.

How rare is such a steady rest? I ran the same test on all 12,000 light curves of [Anilkumar and others (2026)](https://arxiv.org/abs/2607.28510), as far as they have enough quiet years before the flare and enough years after it:

| Flares | Could be tested | Keep a steady blue rest |
|---|---|---|
| known torn stars | 28 | 2 (one is AT 2019qiz, famous for its leftover disc) |
| known supernovae | 464 | 3, all of the rare, extremely bright kind SLSN-II (one is AT 2019fdr, whose nature is disputed) |
| known active cores | 181 | 32 |
| unknown | 1,487 | 25 |

So the rest speaks against an ordinary supernova. An extremely bright one or an active core can have it too. The 25 unknown ones are in [steady_rest.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/torn_stars/steady_rest.csv). Most of them flicker up and down afterwards, like active cores. Only two show one sharp flare, a smooth fade and then a flat line: ZTF20aapdqlk, and the next one.

**AT 2019hbh** (ZTF19aavihif, 18:33:19.43 +34:41:03.4, in Lyra) has been in the register since 29 May 2019, reported by J. Nordin and others for ZTF, but without a class. It shot up within four weeks, was brightest in early June 2019 (magnitude 19.4), stayed blue, and faded to a steady rest of about 10 microjansky that has now lasted from 2021 to the end of the data in autumn 2024. The dust glowed as well, with about three times the normal infrared light. I found no paper about it. It is in three tables ([1](https://arxiv.org/abs/2111.09391), [2](https://doi.org/10.1051/0004-6361/202451340), [3](https://arxiv.org/abs/2607.28510)), and the third gives it 60% for a torn star. Flare, dust glow and steady rest together make it one of the better cases I have seen here.

**Both can still be checked.** A steady rest means that there is still something to look at: with an ultraviolet or X-ray telescope, or with a big one for a spectrum. ZTF20aapdqlk stands high in the evening sky in winter.

## The strongest of the others

"Distance" is how long the light travelled, in billion years. A ~ means it is estimated from the colours of the galaxy.

| Flare | Place (J2000) | Lit up | Distance | Extra evidence |
|---|---|---|---|---|
| **ZTF18abtnfnq** | 08:10:16.70 +49:08:19.5 | summer 2018 | ~1.5 | strong dust glow, 3.6 times brighter than before; quiet galaxy |
| **ZTF18abwgaek** | 00:15:15.29 +03:23:28.2 | September 2018 | 1.3 | dust glow; spectrum years later with a broad hydrogen line |
| **ZTF19abdyhfe** | 00:46:47.20 +15:18:46.0 | November 2018 | ~4 | dust glow, almost four times brighter than before; faded over three years |
| **ZTF19aalxxmt** | 08:01:21.33 +05:01:39.6 | January 2019 | ~3.6 | soft X-rays from spring 2020 on, fading; dust glow |
| **ZTF21abtykjw** | 02:40:07.07 −11:17:39.4 | between February and July 2021 | ~4.2 | dust glow, four times brighter than before |
| **ZTF19aarnmmo** | 15:07:29.30 +33:34:51.6 | April 2019 | 1.0 | spectra before and during; weak dust glow |
| **ZTF22aauudjn** | 19:25:09.99 −07:28:15.3 | July 2022 | ~1.6 | has hardly faded in three years; dust glow, still growing in 2024; elliptical galaxy |
| **ZTF19aaxoxod** | 01:34:48.20 +30:04:37.3 | spring 2019 | 3.3 | spectrum during the flare |
| **ZTF21aceftwp** | 16:12:48.50 +24:59:23.2 | September 2021 | 1.5 | spectrum during the flare |
| **ZTF21abecozv** | 21:30:36.23 −13:11:07.5 | spring 2021 | ~2.5 | dust glow |
| **ZTF20abolloq** | 01:53:31.28 +06:37:42.9 | between February and July 2020 | ~5.7 | dust glow |
| **ZTF20acehnvn** | 00:53:32.79 +34:11:12.8 | mid-2020 | 2.0 | dust glow |
| **ZTF20abaeuwr** | 17:54:58.94 +38:25:45.7 | May 2020 | ~2.8 | the infrared rose with the flare |
| **ZTF20abluzvg** | 17:28:44.17 +25:32:57.8 | June 2020 | ~7.2 | extremely powerful, red quiet galaxy; stayed hot in ultraviolet light (Swift) |
| **ZTF19aailksu** | 12:26:19.82 +28:57:15.8 | January 2019 | ~6.0 | very hot, red quiet galaxy |

**ZTF19aalxxmt** has the most kinds of evidence. The place was dark, then a blue light rose for two to three months in early 2019 and faded for two years. The infrared light of the galaxy at 3.4 µm rose by two thirds in the same year and then sank slowly. And there are X-rays:

- On 24 April 2020 the X-ray telescope eROSITA scanned that part of the sky and saw a source 3″ away, within its margin of error ([first catalogue](https://arxiv.org/abs/2401.17274), 1eRASS J080121.2+050136). The chance that an unrelated source sits this close to one given place is about 1 in 10,000, and about 1 in 1,000 that this happens to any of the four candidates here that eROSITA covers. In the [second catalogue](https://arxiv.org/abs/2607.27772) of July 2026 the eROSITA team's own program links the source to this same galaxy (3eRASS J080121.1+050139).
- It probably faded. The first scan brought about 13 X-ray photons. The next two, half a year and a year later, brought only about 7 in twice the time. So the source seems to have dropped to about a quarter. **This is weaker than I first wrote.** With so few photons a steady source would look like that in about 1 of 50 to 1 of 200 cases, depending on how one counts. And among 326 other sources of that strength in the same strip of sky, 1 in 9 dropped as much, because ordinary active cores flicker too.
- **It is very soft, and that is the best evidence.** Of the 20 photons only one or two had more than 1 keV, and about half had less than 0.5 keV. Of 1,268 sources of that strength in the same strip of sky, only 7 have so large a share of the lowest energies. From a black hole that feeds all the time you would expect about five photons above 1 keV.
- If the distance is right, the X-rays were at first about ten billion times as strong as all the light of the Sun.

A blue flare, warm dust and soft X-rays that fade are what a torn star should give. Still, 20 photons are few, and there is no spectrum. A star of magnitude 19 stands 5″ from the flare, but stars like that do not give off so many X-rays. The flare is in one published table without a class, and the X-ray source is in eROSITA's public lists. But it is in none of the papers on torn stars from eROSITA that I checked ([1](https://arxiv.org/abs/2508.08389), [2](https://arxiv.org/abs/2504.08424), [3](https://arxiv.org/abs/2501.04208), [4](https://arxiv.org/abs/2512.12480)), nor in the full catalogue of the third. As far as I know, nobody has put the two together before.

**ZTF21abtykjw** was bright when ZTF looked again in summer 2021 and then faded smoothly for three years. Half a year after the start, the infrared light of the galaxy began to climb. In mid-2022 it was four times as strong as in the years before. The colour of the infrared fits dust that was first heated to about 1,600 K, near the point where dust evaporates, and then cooled to about 1,000 K. (I first wrote 1,900 and 1,150 K; the level before the flare was set too high.) If the distance is right, the dust alone gave off about 1.5 × 10⁵² erg by mid-2024. That is far more than the light of a normal supernova. Nobody seems to have listed this one.

**ZTF19aarnmmo** has spectra from 2004 (Sloan) and from February 2022 (DESI), when the flare was three years old. The second one contains extra smooth blue light, and no lines of glowing gas. The light came in two humps, one in spring 2019 and one around the turn of 2020 to 2021, and by summer 2025 it was gone. The LAMOST telescope has two more spectra from before the flare (May 2014 and 1 March 2019). The Swift telescope happened to look there five times in September and October 2019, for 56 minutes in all, and caught a single X-ray photon. The two humps and the lack of X-rays do not rule out a torn star, but a black hole that feeds in fits fits as well. The black hole there has about 100 million times the mass of the Sun, judging by how fast the stars move. That is near the upper limit at which a star like the Sun is still torn apart outside the black hole and not swallowed whole.

**ZTF22aauudjn** was quiet until mid-2022, jumped up within weeks and is on a plateau since: in autumn 2025, after more than three years, it still gave about three quarters of the extra light of autumn 2022. A torn star has usually faded a lot by then. **So a black hole that switched on and kept feeding is at least as likely here.** It lies behind a lot of dust of our own Milky Way. The Sloan survey estimates a redshift of 0.126 ± 0.034 from its colours. It may still be shining. The Sun is in the way until spring 2027. A spectrum then could settle what it is.

**ZTF18abwgaek** was blue, about 13,000 K hot and gone after a year and a half. DESI took a spectrum of the galaxy in January 2022, more than three years after the flare. It has a broad line of hydrogen (about 1,400 km/s wide). That can be left over from the flare, or come from a weak active core. **ZTF18abtnfnq** and **ZTF19abdyhfe** have no spectrum that I know of. Their dust glows were found by [Necker and others (2025)](https://doi.org/10.1051/0004-6361/202451340); more flashes behind such glows are on the page [dust_glows](../dust_glows/README.md).

**ZTF19aaxoxod** and **ZTF21aceftwp** were caught by the DESI survey during their flares. Both spectra can be explained as an old galaxy plus a smooth glow of 13,000 to 14,000 K. Neither shows the broad gas lines of a black hole that feeds all the time.

![Spectra](spectra.jpg)

*Public spectra from DESI, taken during the flares. After the light of the galaxy (brown) is taken off, a smooth hot glow is left (blue).*

**ZTF20abluzvg** and **ZTF19aailksu** were the most powerful, if the distances hold: true brightness about −23.6 and −22.7. Both sat in red galaxies that show no sign of a feeding black hole, and both stayed much bluer than a supernova of that age. ZTF19aailksu was hotter than about 25,000 K for about three months. Hot, powerful flares in red galaxies make up a [small group of their own](https://arxiv.org/abs/2602.21624) among the known torn stars.

ZTF20abluzvg has more. Somebody had the Swift telescope look at it nine times between 10 October and 29 November 2020, under its ZTF name. I found no paper about it, so I measured the public pictures myself ([swift_uv.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/torn_stars/swift_uv.csv)). It was bright in ultraviolet light on all nine days. Its temperature was about 24,000 K at all three times I could measure: 24,000 ± 1,000 K in mid-October, 24,000 ± 1,500 K around 3 November and 24,000 ± 4,000 K in late November (simple glowing-body fits, with the estimated distance). An ordinary supernova cools in that time. The slowest of the very bright supernovae may hardly cool, because at this distance the seven weeks are only four weeks for the star itself. So the temperature alone does not decide it. What speaks more for a torn star is the place: within 0.1″ of the centre of a big red galaxy, where few heavy young stars are left to explode. In six and a half hours in all, Swift saw no X-rays from it. (Until 26 December 2026 this page said 21,000, 25,000 and 26,000 K, so slowly getting hotter. That was a mistake of mine: I had taken out the dust of our own galaxy twice in part of the data, and a faint star 3.9″ away was in the measuring circle.)

## The others

Here I have the light curve and the galaxy, and little more. Places and numbers are in [candidates.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/torn_stars/candidates.csv).

| Flare | Lit up | Distance | Note |
|---|---|---|---|
| ZTF19aavvvza | spring 2019 | ~5.3 | blue and powerful |
| ZTF21aalvbfs | January 2021 | ~2.8 | stayed blue |
| ZTF18aauefot | May 2018 | ? | added on 26 December; blue for three months, gone within a year, no dust glow. The shortest and least certain of the 2018 ones |
| ZTF20acpmkls | October 2020 | ? | stayed blue |
| ZTF22abgnfiy | August 2022 | ~1.7 | stayed blue |
| ZTF22abroeku | October 2022 | ~1.8 | short, blue |
| ZTF21aaicbdb | autumn 2020 | ~3.4 | faint, slow |
| **ZTF19aawmgso** | April 2019 | ~1.6 | added on 26 December; small round galaxy with no sign of a feeding black hole; full light for a month, still blue when it was at a third, gone within a year; modest for a torn star (true brightness about −18.4), so an unusual supernova is possible too |
| ZTF20aahjpsu | late 2019 | 3.0 | DESI spectrum of 2021 shows no broad lines; the infrared rose a little and stayed up |
| ZTF21aaekiqw | autumn 2020 | ~5.4 | powerful |
| ZTF22aacubpe | mid-2021 | ~3.1 | still on in 2024, infrared rising; perhaps a black hole that woke up |
| ZTF24aaupreu | May or June 2024 | ~5.2 | the galaxy looks like a blue dot: could be a quasar that flared |
| ZTF24aaqqhno | spring 2024 | ~7.6 | the same caution |

## How I looked

I took ZTF alerts at the centres of galaxies that nobody had registered, and the 6,030 flares without a class in the table of [Anilkumar, van Velzen and others (2026)](https://arxiv.org/abs/2607.28510). For each I built the whole light history from 2018 on. A flare passed if the place was quiet before, if there was one flare only, if it was blue and stayed blue, and if it faded slowly.

I tried that rule on flares whose nature is known:

| Known as | Passed |
|---|---|
| torn stars | 27 of 66 |
| supernovae | 5 of 1,042 |
| cores that feed all the time | 251 of 5,113 |

So the rule misses more than half of the torn stars, and it hardly ever lets a supernova through. But one in twenty of the active cores passes, and there are far more of those. **Passing the rule alone proves little.** That is why I then looked at each one by hand: the infrared colour and history of the galaxy, old spectra, X-ray and radio lists, quasar lists. Three that had passed were dropped because public spectra show a quasar (ZTF21aalyjug, ZTF21aamgrrs) or a broad hydrogen line (ZTF21aaoethb).

**A correction.** The first version of this page (26 December 2026) also had the flare ZTF21acdsrxc, with the strongest dust glow of all. It was already explained. [Qian Yang and others](https://arxiv.org/abs/2408.16183) had found it before (they call it J0952+2229) and took a spectrum in January 2024. It shows broad lines of hydrogen that were not there in 2005: a black hole that switched on and keeps feeding. I had missed their paper. It also shows how easily such a black hole passes for a torn star with the data used here.

## What is not proven

- No candidate here has a spectrum that names it. Each could also be a black hole that is usually faint and flared up once, and a few could be rare, very bright supernovae.
- Distances with a ~ come from colours. They can be off by a fifth or more, and with them the true brightness.
- The infrared of ZTF21abecozv crept up a little in the years before the flare. That speaks for a black hole that was already feeding slowly.
- ZTF20abolloq sits 0.3″ beside the centre of its galaxy as measured, more than the others (all within 0.27″).
- The galaxy of ZTF19aalxxmt has no measured distance. The Swift telescope happened to have the place at the edge of its view many times until 2025, but only for seconds or a few minutes each. Those short looks show nothing bright, and they are too short to say more.
- The infrared values come from single pictures of the NEOWISE satellite. For faint galaxies these catch only the lucky, bright moments. So at 4.6 µm, below about 200 microjansky, the values are too high and small changes mean nothing. The strong glows named above are far over that.
- For ZTF19aaxoxod, two published tables prefer a feeding black hole. The spectrum does not show one, but a weak one could hide in it.
- On 26 December 2026 I went through the target lists of the Swift, XMM-Newton, Chandra and NICER telescopes for all of them. Only ZTF20abluzvg was a target itself.
- SIMBAD did not answer while I checked. "On no list" means the lists named here.

## Who was first

- **ZTF** took the pictures and sent the alerts, and the **ALeRCE** broker sorted them. All of these were seen by software on the first night.
- **[Anilkumar, van Velzen and others (2026)](https://arxiv.org/abs/2607.28510)** list ZTF19aarnmmo, ZTF22aauudjn, ZTF19aaxoxod, ZTF21abecozv, ZTF20acehnvn, ZTF20abaeuwr, ZTF21aalvbfs, ZTF20acpmkls, ZTF22abgnfiy, ZTF22aacubpe, ZTF20aapdqlk, ZTF18abtnfnq, ZTF18abwgaek and ZTF18aauefot among 12,251 flares in galaxy centres. Their program gives a high chance of a torn star to ZTF20aapdqlk (90%), ZTF22aauudjn, ZTF21abecozv, ZTF20abaeuwr, ZTF21aalvbfs, ZTF20acpmkls, ZTF22aacubpe and, less so, ZTF22abgnfiy. They name other flares as their best candidates; those are theirs and are not repeated here.
- **[van Velzen, Stein and others (2024)](https://arxiv.org/abs/2111.09391)** list ZTF19aarnmmo, ZTF19aalxxmt, ZTF18abwgaek and AT 2019hbh without a class, and ZTF19aaxoxod as an active core.
- **[Yang and others (2025)](https://arxiv.org/abs/2408.16183)** list ZTF20acehnvn (their J0053+3411) among 653 galaxies whose black hole may have switched on. They took no spectrum of it.
- **[Garretson and others (2021)](https://arxiv.org/abs/2112.10766)** list ZTF20abluzvg and ZTF19aavvvza as possible superluminous supernovae.
- **[Necker and others (2025)](https://doi.org/10.1051/0004-6361/202451340)** list the dust glows of ZTF20aapdqlk, ZTF18abtnfnq, ZTF19abdyhfe and AT 2019hbh, without the flares of the first three.
- The other twelve flares I found on no list: ZTF19abdyhfe, ZTF21abtykjw, ZTF21aceftwp, ZTF20abolloq, ZTF19aailksu, ZTF22abroeku, ZTF21aaicbdb, ZTF20aahjpsu, ZTF21aaekiqw, ZTF24aaupreu, ZTF24aaqqhno and ZTF19aawmgso.

If you know of an earlier report of one of these, please open an issue and I will credit it. The measurements are in [measurements.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/torn_stars/measurements.csv) and [infrared.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/torn_stars/infrared.csv).

---

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: public ZTF light curves and photos (IRSA, and the copy kept by the SNAD team), Swift (NASA HEASARC), light curves of Anilkumar and others 2026 ([Zenodo](https://doi.org/10.5281/zenodo.21628415), CC BY 4.0, averaged over ten days here), ALeRCE, NEOWISE and AllWISE (IRSA), eROSITA-DE DR1 and DR2 (Merloni and others 2024, Ramos-Ceja and others 2026), DESI DR1, SDSS, Pan-STARRS1, Legacy Surveys / D. Lang (Perimeter Institute). Lists checked: Transient Name Server, Milliquas, VSX, 4XMM, Chandra Source Catalog, Swift, ROSAT, eROSITA (first and second catalogue; they cover only half the sky, and only some of these flares), FIRST, NVSS, VLASS, RACS, LoTSS.
