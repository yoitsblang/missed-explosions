# Results of the exam

The rules are in [exam_rules.md](exam_rules.md), pushed 28 December 2026, 05:12 (US East), before the data were fetched.

## Test 1: Gaia's speeds. Verdict by the rule: **no answer** (28 December 2026)

Gaia measured the speed of the pair 65 times between September 2014 and September 2019, all marked valid, typical error 4.1 km/s. All of them are in [exam_speeds.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_third_star/exam_speeds.csv).

| | *s* (1 = third star as predicted, 0 = none) |
|---|---|
| All data | **0.98 ± 0.35** |
| Without the old data | **1.28 ± 0.46** |

The value sits where the third star should put it, but it is only 2.8 errors away from zero, and the rule asked for more than 3. So this is not a pass. It is not a fail either.

| Year | Passages | Speed left over after the 10.9-day orbit, km/s | Predicted (all data / without old) |
|---|---|---|---|
| 2014 | 4 | +4.2 ± 2.4 | +3.5 / +2.2 |
| 2015 | 5 | +0.9 ± 2.0 | +3.3 / +2.5 |
| 2016 | 7 | +2.9 ± 1.5 | +1.8 / +1.5 |
| 2017 | 17 | +1.5 ± 1.0 | +0.5 / +0.4 |
| 2018 | 13 | −1.1 ± 1.0 | −1.9 / −1.5 |
| 2019 | 19 | −2.5 ± 1.0 | −3.1 / −2.4 |

What came along for free: the brighter star of the pair swings with 51 km/s, and the orbit is slightly oval (0.08), as the uneven spacing of the eclipses says too.
Weak point: even the best fit leaves more scatter than Gaia's errors allow (chi-square 112.6 for 60), so the errors of *s* above are already widened by a third.

**What would settle it:** about six good spectra (error under 1 km/s) spread over one 10.9-day orbit in 2027. The frozen model says that the pair as a whole then moves **5.4 ± 0.2 km/s** faster away from us than at the end of 2019 (5.0 ± 0.4 without the old data). For a plain pair the difference is 0.

## Test 2: ASAS-SN. Verdict by the rule: **no answer** (28 December 2026, 19:02 US East)

ASAS-SN photographed the star 12,415 times (good points only) between April 2014 and December 2026. The program that was pushed before the data existed for me, [code/exam_asassn.py](code/exam_asassn.py), was run once, unchanged.

| Years | Nights with an eclipse | Eclipses late by, minutes | Predicted, all data | Predicted, without the old data |
|---|---|---|---|---|
| to 2015 | 15 | **−23 ± 11.8** | −24.4 | −14.1 |
| 2016 to mid 2018 | 23 | −7 ± 11.1 | −4.7 | −0.8 |
| mid 2018 to 2020 | 53 | +4 ± 3.0 | +1.9 | +2.3 |
| 2021 to 2023 | 64 | −1 ± 2.0 | −1.9 | −2.1 |
| 2024 to 2026 | 63 | +1 ± 2.0 | +0.4 | +0.4 |

All five groups lie within one error of the prediction. But a plain pair, with 0 everywhere, is only 1.9 errors away in the one group that could tell them apart, and the rule asked for more than 3. The early pictures of ASAS-SN are too few and too coarse. So this is not a pass.

**Where that leaves the third star:** both tests came out where the third star puts them, and neither was sharp enough to count. It stays a well supported candidate, not a proven star. The next real chances are six good spectra in 2027, and the eclipses in [eclipse_times_corrected.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_third_star/eclipse_times_corrected.csv).

Data: ASAS-SN Sky Patrol (Shappee and others 2014, Kochanek and others 2017, Hart and others 2023).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
