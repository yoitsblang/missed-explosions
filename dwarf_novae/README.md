# 53 stars that keep erupting, 45 of them on no list I found

A dwarf nova is a pair of stars. A white dwarf, the size of the Earth but as heavy as the Sun, pulls gas from its neighbour. The gas collects in a disc, and every few weeks or months the disc tips over and becomes ten to a hundred times brighter for some days. Then it starts again.

The Zwicky Transient Facility (ZTF) in California has photographed the northern sky since 2018. Its computers sent out alerts about all 53 stars on this page, some of them dozens of times. For 45 I found no entry in any list of variable stars or white-dwarf pairs.

![Light curves of six of the stars](lightcurves.png)

*Each point is one picture. One bad picture of ZTF18aagqibq (29 March 2018) is left out.*

## What is new and what is not

- **45 stars** were on none of the lists I checked. The list check covers the variable star index VSX (copy of 18 October 2026), 35 catalogues at VizieR, the lists of the ASAS-SN, Catalina, MASTER and SNAD projects, the Transient Name Server, X-ray lists, Skydex, and on 27 December the star numbers named on GitHub and in the Zenodo records I hold a copy of.
- **They were not invisible.** I started from 12,518 ZTF sources that the ALeRCE project's programs label "CV/Nova", so a computer had already sorted them. And Gaia's fourth data release (2 December 2026) gives 18 of the 45 the automatic label "CV" (white dwarf with a companion). As far as I can see nobody had looked at them one by one and named them.
- **Four** were posted on Skydex by the user green-notes on 11 December 2026, before me: ZTF22aatpcei, ZTF20aacdugl, ZTF19aakzitx and ZTF21acabijj.
- **Two** are in the ATLAS list of variable stars of 2018 with the mark "dubious": ZTF19aaqwqtj and ZTF18acfdnqs. They are not dubious, they erupt. **Added on 27 December:** the first one is not new at all. Schwope and others ([arXiv 2607.28066](https://arxiv.org/abs/2607.28066), July 2026) list it as 1eRASS J101942.7-263136, a white-dwarf pair found with the X-ray telescope eROSITA, type "dwarf nova, candidate". They also have a spectrum of it, which proves the white-dwarf pair. The credit is theirs.
- **One** (ZTF18aapsloa) is in a list of possible young stars, because of its infrared colours. That it erupts is not said there.
- **One was lost for 58 years**, see below.

## A star lost since 1968

In 1968 Lukas Plaut published variable stars found on photographic plates. One of them got the name V1659 Oph. The star catalogues list it as a Mira, a slowly pulsating red giant. At the place they give stands a star that shows no change in 784 ZTF pictures.

13 arcseconds beside it sits ZTF19aayycdr. It erupts from about 20.2 to 17.1 magnitudes in green light (in red it rests at 19.5), which fits the range Plaut saw on his blue plates (17.5 to fainter than 19.4). There are five red giants within 75 arcseconds, but none that is known to change. So V1659 Oph is **very likely** this dwarf nova, and the catalogues point at the wrong star and name the wrong type. The original plates or Plaut's finding chart would prove it.

## Some that are worth a look

- **ZTF19abjpjoj** rises 5.7 magnitudes, a factor of 190, to magnitude 15.3. In eight years ZTF saw five outbursts. An amateur telescope can follow the next one.
- **ZTF18aapsloa** erupts up to magnitude 14.3 and still went unnoticed, because a star about 13 times brighter stands 1.14 arcseconds beside it and drowns it out. It glows strongly in the infrared. What kind of star it is remains open.
- **ZTF18aagqibq** has been bright since September 2026 without a break (last picture 20 December). Some dwarf novae get stuck like that for months.
- **ZTF18abasdhf** erupts about every 20 days and is hot enough to show up in ultraviolet pictures.

## The table

**[stars.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/dwarf_novae/stars.csv)**: place, Gaia numbers (fourth and third release), brightness, number of outbursts seen, usual gap, parallax, earlier lists. `sure` says "probable" for 48 stars and "unclear" for five, which I would not call dwarf novae without a spectrum: ZTF19aayrfpq, ZTF18abjhatv, ZTF18abignug, ZTF18aagqibq and ZTF18aapsloa.

A star is in the table if ZTF saw at least two outbursts of at least one magnitude, not red, rising and fading within 40 days, and if it was not in VSX. Nine of them had a longer bright phase too, of 59 to 179 days (column `longest_days`). All 53 light curves were also looked at one by one.

14 of them are in the [outburst forecast](../outburst_forecast/ISSUE_1b.md) for January 2027 as "candidate (this project)". (The first version had 23, one of them, ZTF20aacdugl, wrongly under that name: green-notes had posted it before me.)

## What could be wrong

- **No spectra**, except for ZTF19aaqwqtj (see above). Only a spectrum proves a white dwarf with a disc. Until then these are candidates, even if the light curves look like the textbook.
- **"No list" means: none that I checked.** The live pages of VSX and the SIMBAD database could not be reached on 26 and 27 December 2026. Somebody may have entered some of the stars after 18 October. If you know an earlier list, please open an issue and I will credit it.
- The number of outbursts is a lower limit. ZTF does not look every night, and the Sun hides each star for some months a year.
- Single parallaxes are weak (many under 3 sigma). Do not turn them into distances without care.

## Corrected on 27 December 2026

Gemini went through every number of this page a second time, and I checked its points. None of the 53 is a quasar, and the count of 45 stands. Wrong were: "no spectra" (there is one, by Schwope and others), "no bright red giant within 75 arcseconds" (there are five, none known to change), the resting brightness of V1659 Oph, "a possible Mira" (the catalogues say it without doubt), the distance and brightness of the star beside ZTF18aapsloa, the rule for the table (nine stars had longer bright phases too), and in the table the Gaia numbers of 13 stars (missing, or from the third release beside values of the fourth). The table now gives both numbers.

The list check was done by Gemini, an AI model made by Google; I checked the light curves and V1659 Oph myself.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: ZTF (alerts through ALeRCE, light curves from IRSA), Gaia DR4 (ESA/Gaia/DPAC), 2MASS, GALEX, VSX (AAVSO), GCVS, VizieR (CDS).
