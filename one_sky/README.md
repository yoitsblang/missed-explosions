# One sky: does space grow equally fast in every direction?

![24 real pictures of galaxies in which one of these stars exploded](galaxies.jpg)

Nearly everything we believe about the universe rests on one assumption: seen on the large scale, it is the same in every direction. In 2025 several teams found hints that this may be off by two to four per cent, with space growing at a slightly different speed on one side of the sky ([Boubel and others](https://arxiv.org/abs/2412.14607), [Stiskalek and others](https://arxiv.org/abs/2509.14997)). If it is true, it is one of the biggest things in physics. But their brightnesses come from many telescopes, north and south, and [a small mismatch between telescopes can fake such a lean](https://arxiv.org/abs/2601.11139).

So here is a test where every single brightness comes from **one telescope that sees the whole sky: ESA's Gaia**. White dwarfs that blow up (type Ia supernovae) all shine about equally bright. If they look too faint on one side, space grows differently there.

## The answer

**No decision.** Honest and boring.

![Map of the 416 supernovae, and the three claims next to this test](one_sky.png)

| Direction claimed by | Claim (magnitudes) | This test |
|---|---|---|
| Cosmicflows-4 (Stiskalek and others 2025) | 0.087 ± 0.019 | 0.048 ± 0.043 |
| Boubel and others 2025 | 0.063 ± 0.016 | 0.015 ± 0.038 |
| Pantheon+ (Stiskalek and others 2025) | 0.049 ± 0.013 | 0.031 ± 0.038 |

- All three of my numbers fit with "no lean at all", and all three also fit with the claims. My error bars are too wide to tell.
- If I shuffle the 416 supernovae over the sky at random, the result is at least this lopsided 40 per cent of the time. So nothing sticks out in any direction.
- What can be said: a lean of more than about 0.10 magnitudes (4.5 per cent in the speed) in any direction is unlikely (95 per cent limit).

## Why put up a "don't know"?

- Because I had promised myself an answer either way, in rules written before the first look. The record with every change and time is in [RULES.md](RULES.md).
- Because it shows what is missing. The 167 supernovae with a well-known date and a measured galaxy scatter by only 0.18 magnitudes. The 132 that Gaia saw on two nights only, with no date from anyone else, scatter by 0.54. With good dates for all of them, or a few hundred more, this method can settle the largest claim.
- Because the table may help others: [one_sky.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/one_sky/one_sky.csv) has 416 type Ia supernovae with Gaia DR4 brightness, date, colour, redshift and how much each one is too bright or too faint.

## How it was done

1. Gaia DR4 light curves of 1,099 known type Ia supernovae, read from ESA's public files. 51 of the 416 used are types found by [this project](../supernovae/register_types.md); without them the answer is the same.
2. Brightness, speed and colour with the standard model SALT3. The date of the peak came from public ZTF alerts, the Pantheon+ table or the Open Supernova Catalog where they had it. The brightness is always Gaia's.
3. Distances from measured galaxies where possible (NED, DESI, SDSS).
4. All choices were made while the directions were hidden. I hid fake leans in shuffled skies 900 times: the program gave them back within 2 per cent, with honest errors.
5. One look at the real sky. All numbers it printed: [result.txt](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/one_sky/result.txt). [Programs](code/).

## What went wrong on the way

- My first brightness scale for Gaia was 0.06 magnitudes off. That does not change a comparison of directions, but it was wrong and is corrected everywhere.
- The first check with fake leans failed: my errors came out too large, because the fake skies held no moving galaxies. Repaired and written down before the look.
- One of my own rules (one Gaia night is enough if the date is known) was not carried out by the program at first. Found and repaired before the look.

## Whose data

ESA/Gaia/DPAC (DR4). Types: the Transient Name Server and the teams who took the spectra. ZTF alerts through ALeRCE. Pantheon+ (Scolnic, Brout and others 2022). Open Supernova Catalog (Guillochon and others 2017). Redshifts: NED, DESI DR1, SDSS DR17. Model: SALT3 (Kenworthy and others 2021) through sncosmo. Pictures: DESI Legacy Imaging Surveys / D. Lang (Perimeter Institute).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
