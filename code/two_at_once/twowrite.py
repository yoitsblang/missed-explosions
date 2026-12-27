O='../../'
rows=open('two_rows.txt',encoding='utf8').read()
t=f'''# Two supernovae at the same time in one galaxy

A galaxy like ours makes one or two supernovae in a hundred years. Sometimes two go off within weeks. I looked for all such cases in the official register (Transient Name Server, 23 December 2026) and checked them one by one: **34 pairs in 32 galaxies since 2016, less than 100 days apart, both with a type taken from a spectrum.** For 13 of the pairs I found no text that treats them as a pair.

**Why it matters.** Supernovae of type Ia are the rulers of cosmology: all are thought to have nearly the same true brightness, so the fainter, the farther. Two in the same galaxy are at the same distance. If they do not agree, the ruler has an error, and you can measure how big it is. Two at the *same time* are best, because the same telescopes with the same filters see both.

## Three pairs worth a closer look

![Three pairs](pairs.png)

*Top: the galaxies (Legacy Surveys). Bottom: light from the Zwicky Transient Facility. Bars are measuring errors.*

**[SN 2026bzj](https://www.wis-tns.org/object/2026bzj) and [SN 2026bzn](https://www.wis-tns.org/object/2026bzn): two type Ia found on the same exposure.** On 1 February 2026 ZTF saw both for the first time, 25″ apart, magnitude 17.45 and 17.51 in green light. Galaxy LEDA 3900214, redshift 0.0439 for both. One sits next to the centre, the other about 70,000 light-years out. I found no paper or note that compares them. The public light curves have only three nights, so whoever has more data (ATLAS, Pan-STARRS) can do much better.

**[SN 2025ewa](https://www.wis-tns.org/object/2025ewa) and [SN 2025gzd](https://www.wis-tns.org/object/2025gzd): two type Ia, 17 days and 2″ apart.** Galaxy LEDA 774576, redshift 0.060. They are so close together that telescopes with blurry pictures see one light. Anyone who uses either one should check for the other's light in the measurement. No text found about the two together.

**[SN 2026lba](https://www.wis-tns.org/object/2026lba) and [AT 2026pqx](https://www.wis-tns.org/object/2026pqx): the second was never typed.** SN 2026lba is a type Ia. Two months later a new light came up 3.3″ away, on the other side of the centre of the same galaxy (redshift 0.0777, SDSS and DESI). It rose at the same pace to almost the same brightness: green magnitude 18.48 against 18.56, red 18.72 against 18.76. That is how a second type Ia would look. Without a spectrum it stays "probably". It is not one supernova seen twice through a gravitational lens: the galaxy is at the same distance as the supernova, not in front of it.

## Mistakes in the register found on the way

- **[SN 2025fba](https://www.wis-tns.org/object/2025fba) is almost surely [SN 2025cuf](https://www.wis-tns.org/object/2025cuf).** It has one single point (GOTO, magnitude 19.2, 17 March 2025), 6″ from SN 2025cuf, which was at its brightest that same day at magnitude 16.2. ZTF looked at the spot every few nights and never saw a second light. The spectrum of "SN 2025fba" shows a type Ia two weeks after its peak, which is just what SN 2025cuf was then.
- **[SN 2019zhs](https://www.wis-tns.org/object/2019zhs) is [SN 2020af](https://www.wis-tns.org/object/2020af).** The first position was 7″ off. Known since ATel 13378; the register still has two names and two types.
- **[SN 2016ija](https://www.wis-tns.org/object/2016ija) stands in the register's table as type II.** It is a type Ia behind a lot of dust (Tartaglia and others 2018).
- [AT 2020lgj](https://www.wis-tns.org/object/2020lgj), [AT 2024nqr](https://www.wis-tns.org/object/2024nqr) and [AT 2024pgd](https://www.wis-tns.org/object/2024pgd) have spectra (type Ia) in papers and notes, but no type in the register.

## All 34 pairs

"Days" is the time between the two discoveries. The last column says who wrote about the two *as a pair* before; "none found" means that I did not find it, not that nobody noticed. David Bishop's supernova pages list nearly every one of these supernovae with its galaxy.

| First | Type | Second | Type | Days | Apart | Galaxy | Written about as a pair |
|---|---|---|---|---|---|---|---|
{rows}

NGC 5605 counts three times: it had three supernovae in eight days (AstroNote 2022-5). As tables: [both_types_known.csv](both_types_known.csv) and [second_one_never_typed.csv](second_one_never_typed.csv), 26 more pairs in which at least one light has no type (10 of them well measured).

## How it was done

1. Every pair in the register less than 100 days apart in time and less than 20″ apart on the sky, or less than 200,000 light-years apart if both have a redshift.
2. Out: the same explosion entered twice, streaks and stray points, active galaxy cores, novae in the Andromeda galaxy, foreground stars, and pairs in two neighbouring galaxies.
3. A picture of every pair was looked at, and the ZTF light curves were compared.
4. A second, independent check tried to break every pair. It broke two of my five best "twins" (the first two mistakes above), found five pairs that I had missed, and found that two "new" ones were already published. The list here is the corrected one.

**What would make it more convincing.** AT 2026pqx has faded, so a spectrum of it is no longer possible. But the ATLAS and Pan-STARRS measurements of all three pairs exist and could settle how alike they are.

**First to work on this:** Graham and others 2022, Kelsey 2023 and Dhawan and others 2024 studied supernova "siblings" in general; the closest pair in time that Dhawan and others give is SN 2020ksl and AT 2020lgj, with peaks 5 days apart. David Bishop keeps a [page of double supernovae](https://www.rochesterastronomy.org/snimages/double_sn.html).

*Register: public table of December 2026. Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang; second check by Gemini, an AI model made by Google. Not peer reviewed. ZTF alerts through the ALeRCE broker. Pictures: Legacy Surveys. Redshifts: Transient Name Server, SDSS, DESI.*
'''
open(O+'README.md','w',encoding='utf8').write(t)
