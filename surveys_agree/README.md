# When two surveys agree, can both be wrong?

*31 December 2026. The question came from a reader who knows these catalogs well.*

A quasar's redshift tells how far away it is. Two big sky surveys, SDSS and DESI, measured many of the same quasars, each with its own telescope. When both give the same number, everybody trusts it. But both read visible light and use similar software, so in principle they could make the same mistake.

So I asked a third witness. NASA's SPHEREx satellite looks in the infrared, where hydrogen's strong red line ends up. It sees a different part of the spectrum than the two surveys.

![The redshift of 69 quasars by SPHEREx and by Gaia, against the value of the two surveys](third_witness.png)

## What came out

**No shared mistake.** I looked where one is most likely: bright quasars where SDSS and DESI agree, but the Gaia satellite gives a clearly different value and is sure of it.

| Group | Tested | SPHEREx gives a clear answer | Backs the surveys | Backs Gaia | Something else |
|---|---|---|---|---|---|
| Gaia differs | 150 | 69 | **69** | 0 | 0 |
| Ordinary ones, drawn at random | 60 | 36 | 35 | 0 | 1 |

- **Gaia is the one that slipped, 69 times out of 69.** Its little spectra are blurry, and it can take one glowing line for another.
- **The single miss is a near miss.** For Gaia DR4 3850596785416718464 the search gives 2.087 and the surveys 2.151 and 2.159. That is off by 0.0205, and my limit was 0.02. When I let each line have its own strength, the best place is 2.16. So the surveys look right there too. I count it as a miss, because the rule was fixed before.
- **Luck can't do this.** A wrong answer lands within my limit by chance about once in 40 tries. Here 104 of 105 did.

## How often does it happen?

SDSS and DESI have 330,664 quasars in common (within 1 arcsecond). For 307,222 of them the redshifts agree within 0.3 percent. Of those, 7,288 are bright enough for this test and have a confident Gaia value. In 7,128 of these Gaia agrees as well. Only 160 differ, and I tested the 150 brightest.

With 69 clear answers and no shared mistake, the true share among such suspects is most likely below about 4 percent.

## What this does not show

- **105 of the 210 stay open.** SPHEREx doesn't see their hydrogen line well enough. A mistake could hide there, above all if the quasar has weak lines.
- **Only bright quasars,** brighter than magnitude 18.3. Most mistakes in catalogs are among faint ones.
- **Only cases with a Gaia value.** If all three agree and all three are wrong, this test didn't look, except in the random group.
- **One check failed to be useful.** I also ran the test on spectra turned back to front, to count false alarms. But a real strong line stays a strong line when you turn the spectrum around, and 26 of 210 passed. So that number says nothing about false alarms. The agreement itself is the better check.

## How it was done

The rule was written down before the match was made. An answer is clear if the whole quasar pattern stands out by at least 6 sigma, the hydrogen line by at least 5, and the best redshift leads the second best by at least 2. The search doesn't know the published values. It agrees if the difference is at most 0.02 times (1 + z).

All 210 quasars with all values: [table.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/surveys_agree/table.csv). It opens as plain text in any browser.

Data: SDSS DR18 quasar redshifts, DESI Data Release 1, ESA Gaia DR4, NASA SPHEREx public spectral images.
