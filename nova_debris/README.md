# The debris of six novae, growing year by year

A nova is an explosion on the surface of a white dwarf. The debris flies off for years, but from Earth it is so small that it normally takes Hubble or a giant telescope to see it.

The Gaia satellite passed over these stars dozens of times between 2014 and 2020. It never sent home real pictures of them, only thin strips of light. Put together, the strips show the debris of three novae, and how fast it grows.

![Radius of the debris against time](growth.png)

| Nova | Gaia DR4 number | Growth of the radius, per year | Debris ring in the last usable year | What others measured |
|---|---|---|---|---|
| **Nova Delphini 2013** (V339 Del) | 1817026669528976768 | **29.4 ± 0.3** thousandths of an arcsecond (mas) | 162 ± 2 mas, early 2019 | 28.5 ± 0.5 for the core of the fireball in the first six weeks of 2013 (CHARA telescopes, [Schaefer and others 2014](https://arxiv.org/abs/1505.04852), 0.156 mas a day across) |
| **Nova Sagittarii 2015** (V5668 Sgr) | 4048328906465571328 | **65 to 67** | 263 ± 3 mas, 2019 | 67, from Hubble's size in July 2017 ([Takeda and others 2022](https://arxiv.org/abs/2201.04179)) |
| **Nova Centauri 2013** (V1369 Cen) | 5870613848610810880 | **about 90 to 130**, depending on the shape | 447 ± 4 mas, middle of 2018 | I found no published picture of this debris |

All sizes: [sizes.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/nova_debris/sizes.csv).

> **Corrected on 31 December 2026.** Until today this page said that the earliest size of Nova Delphini was a fifth larger than the line (65 mas). A good part of that was my own mistake. Each size comes from many visits put together, and I had fitted one fixed ring to them although the ring kept growing in between. For the first group that is 16 months. I then built artificial rings with a known size of about 56 mas and measured them in the same way. The old method was off by 7 to 11 mas, nearly always too large. The new one, which lets the ring grow inside each group, was off by at most 4. All sizes on this page have been measured again this way. The growth per year in the table had already been fitted with a growing ring and does not change.
>
> The errors in the lists say only how much the sizes scatter from visit to visit. How thick the ring is assumed to be can shift the earliest size of Nova Delphini by about 4 mas more.

## What is new here
- **Nova Delphini has not braked.** The growth of its first six weeks, measured in 2013, still fits five years later: the growth agrees within about 3 percent, the single sizes within 3 to 7 percent. The earliest size, 1.9 years after the explosion, is about 60 ± 4 mas where 54 is expected. I found no published size of its debris after 2013.
- **Nova Centauri's debris seems to be seen here for the first time.** Its shape had been worked out from spectra. If you know a picture, please open an issue.
- **Nova Sagittarii is a check, not a discovery.** Hubble, Keck and ALMA have seen it. Gaia gives Hubble's size, and also Hubble's direction: the debris is a little longer from south-east to north-west (position angle 119 degrees, 7 percent longer; Hubble has 21 to 28 percent).

![The three clouds growing](nova_film.gif)

*The film is a reconstruction. Trust the size, the growth and the empty middle. **Do not trust the bright knots and the corners:** they come from the few directions in which Gaia scanned. Years without data are filled in by calculation, and all three clouds are assumed to grow evenly.*

## Three fainter ones (added in the evening of 30 December)
These are 5 to 12 times fainter than Nova Delphini. I found no published picture of the debris of any of them.

![Size against time for the fainter three](growth_faint.png)

| Nova | Gaia DR4 number | Growth of the radius, per year | Misfit as a plain star / with a ring | Explosion date, worked out backwards (true) |
|---|---|---|---|---|
| **V5579 Sagittarii**, April 2008 | 4063044976214568064 | **15.5 ± 0.3** mas | 6.9 / 2.5 | 2009.6 ± 0.7 (2008.3) |
| **V5592 Sagittarii**, July 2012 | 4052263504534995072 | **19.4 ± 0.5** mas | 3.8 / 1.8 | 2011.4 ± 0.4 (2012.5) |
| **V2659 Cygni**, March 2014 | 1861652994654889856 | about 14, if it grows evenly | 6.0 / 2.3 | 2011.4 ± 1.8 (2014.2) |

Sizes: [sizes_faint.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/nova_debris/sizes_faint.csv).

- **Ordinary stars do not do this.** 26 normal stars, 18 of them from the same three fields, fit as plain points (misfit 1.3 to 2.3). A cloud improves that by 0.17 at most. In the three novae it improves it by 1.9 to 4.4.
- **They are round, not double stars.** A second star would show along one direction only.
- **V5579 has a faint neighbour 1 arcsecond away.** Without the visits in which its light could spill in, the growth is 15.3 a year: the same.
- **V5579 does not follow the line smoothly.** Its middle size lies above it by more than its error. It is larger later than earlier, but the exact rate should not be trusted beyond about 20 percent.
- **V2659 Cygni:** the cloud is certain, that it grows is not. In 2015 it was still too small to see.
- **The fits are not perfect** (misfit 1.8 to 2.5, where 1.4 would be good). A thin even ring is too simple for them, and the true errors are larger than those given. The dates from the backwards test miss by one to two errors for two of them and by three for V5592.
- **V1047 Centauri (2005)** also looks wider than a star, about 170 mas, but its size stays the same. I do not understand that and claim nothing.

## How it was tested
- **Is it growing?** A growing ring fits much better than a ring of constant size, and far better than a second star that stands still. Misfit per measurement (1 is perfect): Delphini 1.19, 4.62 and 40.9. Sagittarii 1.27, 2.12 and 32.4. Centauri 1.43, 1.87 and 14.5.
- **Does it know the date?** The growth was run backwards with the date of the explosion left open. Delphini: 2013.59 ± 0.04 (true: 2013.62). Sagittarii: 2014.97 ± 0.13 (true: 2015.20). Centauri: 2014.21 ± 0.11 (true: 2013.92, the poorest of the three, 2.6 times the error).
- **Ordinary stars.** 128 normal stars went through the same steps as if they were novae. The largest false "cloud" had 4.6 percent of the light, half of them had none. In the three novae the cloud has a third to three quarters of it.
- **Leftover sky light.** A flat background that is left in the strips can look like a wide cloud. So the fits were repeated with a free background for every visit. The clouds stay: Delphini 29.8 a year, Sagittarii 67.6, Centauri 97, and the growing ring is still better than the constant one (misfit 0.79 against 3.78, 0.86 against 1.43, 1.64 against 1.75). For Centauri the difference is small: that it grows is the least certain of the three.
- **Planted clouds.** Made-up rings, discs and blobs were put into the strips of a real star and came back with the right kind and size.

## What this does not show
- **Not the true shape.** A flat ring and a hollow ball fit about equally well. That the middle is emptier than the edge is certain only for Delphini and Sagittarii.
- **Nova Centauri after 2018 cannot be used.** The cloud became wider than Gaia's strips. In the usable years its ring grows a little faster than a simple even growth allows, so its real shape is more complicated than a ring.
- **One published number disagrees.** The same paper that gives Hubble's size for Nova Sagittarii also gives a faster growth from the Keck telescope (100 a year for the radius). I cannot explain that.
- **No distances are given.** They need the speed of the same part of the cloud, and which part that is, is not clear.
- **Other novae.** I looked at the strips of 38 novae. For 12 more the test ran and gave nothing I would stand behind. For the fainter ones a first try gave clouds everywhere, and ordinary stars next to them had the same "clouds". It was leftover sky light. With that light taken out, only the three fainter novae above and V1047 Centauri are clearly wider than a star.

The strips are public (Gaia DR4, `EPOCH_IMAGE`), so anyone can check these numbers. The program that puts them together is my own and is not released yet.

*Data: ESA/Gaia/DPAC (Gaia DR4). 30 December 2026.*
