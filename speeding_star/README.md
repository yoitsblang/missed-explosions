# A dead star whose beat may be getting faster

![the star, its beat, and the clock](speeding_star.png)

**WDJ081751.46−470116.07** (Gaia DR4 5516275095265950592, 08 17 51.4 −47 01 16, brightness G 16.4, about 1,500 light-years away, southern sky) is a very hot white dwarf, the leftover core of a dead star. It gets brighter and fainter by 4 percent every **35.85 minutes**.

And the beat seems to speed up. If that is true, we may be watching a newborn dead star shrink, through its spin, like a skater who pulls in the arms.

## What is what

| | |
|---|---|
| **Seen, solid** | The 35.85-minute beat. Gaia (91 points, 2014 to 2020) shows it with a chance of 10⁻²⁹, and TESS sees the same beat in all six usable sectors (2021 to 2025), right on the star. The light rises slowly and falls fast. |
| **Suspected, not proven** | The beat gets faster: dP/dt = (−3.1 ± 0.4) × 10⁻¹¹, about one thousandth of a second per year. |
| **Maybe new** | I found no earlier report of the beat: not in VSX, not in papers, not on Zenodo under the star's Gaia number. Gaia's own machine table calls the star a variable white dwarf, but gives a wrong beat (12.35 a day instead of 40.17). |
| **Confirmed by others** | Nothing yet. |

## How sure is the speeding up?

- With the error bars as they are, a beat that gets faster fits far better than a steady one (chi-square 91 against 152 for 97 points).
- 236 steady fake stars in the same real noise: the largest false signal was 11, this star has 61.
- No other steady beat near this one fits (16,000 tried).
- Leaving out any TESS sector or any TESS year gives the same value.
- **But:** one of the Gaia points (2018) lies almost four of its errors off the curve. So the beat probably also wobbles a little. If I allow a steady beat to wobble, it fools me **once in 175 times**. That is a suspicion, not a discovery.
- One of the tests I had fixed beforehand failed as written (limit 25, result 47.9). It tried wrong beats, where there is no signal at all, so it was badly built. The 236 fake stars are its replacement, made afterwards.

## What it could be

1. **A young dead star that still shrinks.** Its brightness fits 0.6 Suns at about 72,000 degrees. The Montreal cooling tables say that such a star shrinks on a time scale of about 2 million years; the beat changes on a scale of 2.2 ± 0.4 million years. That fits nicely, but the sum assumes that the whole star shrinks evenly. The dense core hardly does, so the true effect should be weaker.
2. **An unseen companion** that pulls the star back and forth over ten years or more. Then the beat only seems to change, and will turn around again.
3. **A slow pulsation** of the star, which drifts while the star cools.
4. Two stars that spiral together would need about 1.9 Suns of "chirp mass". Two white dwarfs do not have that.

The idea that a young white dwarf spins up by shrinking is not mine: Popov and others proposed it in 2018 for the companion of HD 49798 (13.2 seconds). Others doubt it there (Chen 2022).

## The exam, fixed before the data

**Result, 28 December 2026: "no answer".** ASAS-SN sees the beat every year but too weakly to say whether it speeds up. All numbers: [exam_results.md](exam_results.md). What follows is the text as it stood before the data.

ASAS-SN has watched this part of the sky since 2018 in blue-green light. I have not looked at its data for this star yet; it opens for me on 28 December 2026 at 19:00 (US East).

The steady clock: first wave brightest at BJD(TDB) 2457952.454540 + N × 0.0248943456 days. For each calendar year in which ASAS-SN shows the beat with more than 4 errors, I measure how many minutes it comes early. Then I fit *constant + s × [curve.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/speeding_star/curve.csv)*, with errors widened to the real scatter of the years.

- **Survives:** *s* within 2 errors of 1, and more than 3 errors away from 0.
- **Fails:** *s* within 2 errors of 0 while the error is 0.33 or less, or *s* negative by more than 2 errors.
- **No answer:** anything else.

The finished program is [code/exam_speed.py](code/exam_speed.py). On made-up data it answers correctly if ASAS-SN measures the star to about 5 percent per picture, and says "no answer" if it only reaches 8 to 10 percent. It will be run as it is.

## The forecast

[forecast.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/speeding_star/forecast.csv) gives one bright moment per month from 2027 to 2033, for both cases. It will not be changed.

- **Right:** in 2030 the bright moments come 9 to 15 minutes earlier than the steady clock says.
- **Wrong:** they come within 4 minutes of it.

**What would settle it sooner:** one night with a fast camera on a 1-metre telescope in the south, in 2027 and again in 2028, times the beat to about 20 seconds. A single spectrum would show whether the star is as hot as I think, and whether it has a strong magnetic field.

Data: ESA Gaia DR4 (DPAC), NASA TESS (MAST, TESScut, Brasseur and others 2019), DECaPS2 (Saydjari and others 2023), white dwarf list of Gentile Fusillo and others 2021, cooling tables of Bédard and others 2020. Popov and others 2018: arXiv 1711.02449. Chen 2022: arXiv 2205.09982.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
