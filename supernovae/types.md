# What exploded, and how far away: types and distances for 42 of the 211

![Distances compared, and nine of the spectra](types.png)

Written 28 December 2026. Nobody took a proper spectrum of these supernovae while they were bright, because nobody knew about them. But every time Gaia looked, it also took a very coarse one, a smeared little rainbow. Those came out with its fourth data release this month. So I compared them with the same coarse rainbows of supernovae whose type is known.

**Result: 42 of the 211 get an answer: 19 type Ia, 18 type II, 5 type Ib or Ic. For the other 169 the light is too weak or two types fit equally well.**

**23 of them are official supernovae now.** On 28 December 2026 Brandon Lang sent these types to the Transient Name Server, and it changed their names from "AT" (something new was seen here) to "SN" (a supernova): 14 of type II and 9 of type Ia. I held the others back: the type Ib or Ic answers, because the exam had only 6 of that kind, those where another distance estimate for the galaxy disagrees, those with a noisy or doubtful spectrum, and those that have no register entry yet.

**New: the same program also sorted [278 explosions that others had found](register_types.md) and that had no official type.**

- **Type Ia**: a white dwarf, the dead core of a small star, that blew up completely.
- **Type II**: a heavy star whose core collapsed, with its hydrogen still around it. The hydrogen shows as a strong bump.
- **Type Ib or Ic**: the same, but the star had already lost its hydrogen.

## Why I trust it

**1. An exam with a rule that was fixed before.** I froze the program and its limits, then gave it 296 known supernovae it had never seen, one time.

| | needed | result |
|---|---|---|
| Right type | 90% | **97%** (149 of 153 answers) |
| Right distance (redshift within 0.02) | 90% | **100%** (153 of 153, half of them within 0.003) |

It answered 153 of 293 usable ones and said "don't know" to the rest. All answers: [types_exam.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/types_exam.csv).

**The first version failed this exam** (87% right types). I changed it, froze it again and used fresh supernovae for the second exam. Both are in [code_types](code_types).

**2. A test with things that only look like supernovae.** I gave the frozen program 235 objects from the official register that are known NOT to be supernovae. It should say "don't know" to all of them.

| | objects | wrongly called a supernova |
|---|---|---|
| flaring and changing stars | 143 | 3 (2%) |
| active galaxy cores and torn stars | 87 | **5 (6%)** |
| other rare flashes | 5 | 0 |

All five wrong calls in galaxy cores were "type II". My limit, set before, was 5%. So **type II close to the centre of a galaxy (within 1.5 arcseconds) cannot be trusted**. None of the type II answers below is that close; the nearest is 3.4 arcseconds away. Four type Ia answers are (S7, S29, S38, S192); no core was ever called Ia. All answers: [types_impostors.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/types_impostors.csv).

**3. The galaxies agree.** The program never sees which galaxy a supernova is in. For 19 of the 42, other astronomers have measured the distance of the galaxy. **All 19 agree within 0.01 in redshift.** When I shuffle the 19 distances, not one of 200,000 tries fits that well.

## What is new here

- As far as I can find, these are the first types for any of them. If somebody has published one, tell me and I will add it.
- **For 22 of the 42, the galaxy database NED lists no measured distance of the galaxy.** The supernova itself now gives one, good to about 0.006 in redshift.
- For five galaxies (S10, S17, S29, S40, S83) my value is far from the one in NED. In all five NED only has an estimate from the galaxy's colours ([Bilicki and others 2014](https://ui.adsabs.harvard.edu/abs/2014ApJS..210....9B/abstract)), not a measurement. A spectrum of the galaxy would settle who is right.

## What it cannot do

- About 3 in 100 types will be wrong. For Ib or Ic the exam had only 6 answers (5 right), so take those five with care.
- It cannot tell the finer kinds (IIn, IIb, 91bg and so on).
- The column "my doubt" is my own look at the curves, made after the result. **S54 is mostly galaxy light and much too faint for a type Ia. I would not trust it.**
- For S166 I gave a redshift of about 0.048 [earlier](slow/S213_S166.md), from the hydrogen bump alone. The frozen program says 0.058. Both have an error of about 0.01.

## The list

Distance = how long the light travelled, in million years. It uses the measured redshift of the galaxy where there is one. Without one it is good to about 80 million.

| | Register | Type | Redshift from the supernova | Galaxy, measured | Million light-years | Looks like | My doubt |
|---|---|---|---|---|---|---|---|
| S2 | - | Ia | 0.012 | 0.0181 | 250 | Gaia16bte | much galaxy light; its galaxy also has an active core |
| S3 | AT 2015lc | II | 0.020 | - | 280 | SN2016cok | fit not good in the red |
| S5 | AT 2014jl | Ib/c | 0.028 | - | 380 | SN2019bjv |  |
| S7 | SN 2016jph | Ia | 0.028 | - | 380 | Gaia19ded |  |
| S8 | SN 2016jpi | Ia | 0.024 | 0.0270 | 370 | Gaia17dij |  |
| S9 | AT 2015le | Ib/c | 0.008 | 0.0139 | 190 | Gaia17cgy |  |
| S10 | AT 2017klx | Ia | 0.028 | - | 380 | SN2018bq |  |
| S13 | SN 2015lg | Ia | 0.028 | 0.0243 | 330 | Gaia17cbe |  |
| S14 | SN 2018mzp | II | 0.012 | - | 170 | SN2018pq |  |
| S17 | AT 2016jpj | II | 0.008 | - | 110 | Gaia18anr | the hydrogen bump is unusually broad |
| S18 | SN 2015lk | II | 0.041 | - | 560 | SN2017hcc |  |
| S29 | AT 2015li | Ia | 0.033 | - | 450 | Gaia17avm |  |
| S30 | - | Ia | 0.041 | 0.0362 | 490 | Gaia16ccw |  |
| S31 | SN 2017kma | Ia | 0.053 | 0.0433 | 590 | SN2018bq |  |
| S32 | AT 2015ll | Ib/c | 0.016 | 0.0133 | 180 | AT2014ge |  |
| S35 | SN 2015lp | Ia | 0.049 | - | 660 | Gaia17cdp |  |
| S38 | SN 2015lu | Ia | 0.045 | 0.0425 | 580 | SN2019pig |  |
| S39 | AT 2016jpq | Ib/c | 0.028 | 0.0213 | 290 | Gaia17cgy | noisy |
| S40 | AT 2015lw | II | 0.012 | - | 170 | Gaia16bre |  |
| S51 | AT 2015lm | Ia | 0.041 | 0.0470 | 630 | Gaia19ded | noisy |
| S54 | AT 2016jpo | Ia | 0.008 | 0.0141 | 190 | Gaia18chb | mostly light of the galaxy, and too faint for this type: do not trust |
| S55 | SN 2015lt | II | 0.012 | 0.0163 | 230 | SN2016C |  |
| S56 | SN 2014jr | II | 0.028 | 0.0218 | 300 | Gaia18azh |  |
| S63 | SN 2015mc | II | 0.020 | 0.0160 | 220 | SN2018pq |  |
| S65 | SN 2016jpr | Ia | 0.041 | 0.0421 | 570 | Gaia17axt |  |
| S75 | SN 2014jx | II | 0.028 | 0.0235 | 320 | Gaia17dfx |  |
| S76 | SN 2016jpu | II | 0.028 | - | 380 | Gaia18aon |  |
| S78 | SN 2019abei | II | 0.033 | 0.0290 | 400 | Gaia17axu |  |
| S83 | AT 2017kmm | Ia | 0.075 | - | 990 | Gaia19bqv | noisy |
| S85 | AT 2014jy | Ib/c | 0.020 | 0.0156 | 220 | Gaia17aiq | noisy |
| S94 | SN 2016jpy | II | 0.028 | - | 380 | Gaia18dff |  |
| S98 | SN 2015nb | II | 0.028 | - | 380 | Gaia18bkf |  |
| S129 | SN 2015lf | Ia | 0.045 | - | 610 | Gaia19dad |  |
| S130 | SN 2017klz | II | 0.016 | - | 220 | Gaia17axu |  |
| S132 | AT 2017kmc | Ia | 0.041 | - | 560 | SN2018hkx | noisy |
| S135 | SN 2016jpn | Ia | 0.058 | - | 780 | Gaia16ccw |  |
| S136 | AT 2015ln | II | 0.020 | 0.0261 | 360 | Gaia19bls | noisy |
| S166 | SN 2015mt | II | 0.058 | - | 780 | Gaia19aim |  |
| S171 | SN 2015na | II | 0.037 | - | 500 | Gaia17axu |  |
| S192 | - | Ia | 0.062 | - | 830 | Gaia17dij | noisy |
| S196 | - | Ia | 0.053 | - | 710 | Gaia19dob | noisy |
| S200 | SN 2016jqa | II | 0.045 | - | 610 | SN2018fmf |  |

More columns: [types.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/types.csv). All 42 curves: [types_all.png](types_all.png).

## Credit

The idea of typing supernovae with Gaia's coarse spectra is from [Blagorodnova and others 2014](https://arxiv.org/abs/1404.7150). Spectra: Gaia DR4 (ESA/Gaia/DPAC). Types and distances of the known supernovae: the Transient Name Server and the many people who classified them. Galaxy distances: NED, with the 6dF, SDSS, 2dF, HIPASS and other surveys named in types.csv.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
