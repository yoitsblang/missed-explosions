# The exam: two sets of data this model has never seen

Written and pushed on 28 December 2026 **before** either set of data was downloaded. The time of the commit is the proof. The model is the frozen one behind [forecast.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_third_star/forecast.csv); it is not fitted again. Results will go into a new file, also if they are bad.

## What the model says about the past

From [exam_prediction.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_third_star/exam_prediction.csv), made with [code/exam.py](code/exam.py). "Late" is against the straight clock of the forecast page.

| Year | Third star, all data | Third star, without the old data | Plain pair, no third star | Simple curve through the TESS times |
|---|---|---|---|---|
| 2013.5 | 43 minutes early | 25 ± 6 early | 0 | 54 late |
| 2014.5 | 32 early | 19 ± 4 early | 0 | 42 late |
| 2015.5 | 21 early | 12 ± 3 early | 0 | 32 late |
| 2016.5 | 10 early | 5 ± 2 early | 0 | 23 late |
| 2017.5 | 3 early | 1 ± 1 late | 0 | 16 late |

And the speed of the whole pair along our line of sight, against its own mean of 2014.5 to 2020: +3.4 km/s in 2014.5, 0 in 2017.5, −3.2 km/s in 2019.5 (without the old data +1.9, −0.1, −2.4). A plain pair: always 0.

## Test 1: Gaia's speeds

Gaia DR4 has the speed of bright stars at every single passage (product EPOCH_PARAMETERS_RVS_SINGLE, and DOUBLE if both stars show). I have not looked at them for this star. Only passages that Gaia itself marks as valid count.
Fit: the 10.9358-day orbit of the pair (its period and eclipse times are fixed, its size and roundness are free) plus a constant plus *s* times the predicted curve. *s* = 1 is the third star as predicted, *s* = 0 is no third star.

- **Survives:** *s* is within 2 errors of 1 for one of the two columns, and more than 3 errors away from 0.
- **Fails:** *s* is within 2 errors of 0 while the error is 0.33 or less, or *s* is negative by more than 2 errors.
- **No answer:** anything else, for example too few passages.

## Test 2: ASAS-SN, 2013 to 2026

The shape of the eclipse comes from TESS and is fixed; for each group of years only the time shift is free (and brightness and depth per colour band). Groups: up to the end of 2015; 2016 to mid 2018 (TESS has nothing before 2019); after that the years that TESS also saw, as a check of the method.

- **Survives:** both early groups lie within 2 errors of one and the same column (error of the measurement and of the model together), and the plain pair is more than 3 errors away in at least one of them.
- **Fails:** an early group is more than 3 errors away from both columns, or the plain pair fits both groups within 2 errors while its error is 6 minutes or less.
- **No answer:** anything else.

**Added at 05:22 the same day, still before the ASAS-SN data:** the finished program for test 2 is [code/exam_asassn.py](code/exam_asassn.py). On made-up data it passed the third star three times out of three and a plain pair not once in two (one "fails", one "no answer"). It will be run as it is.

Fair warning: Gaia's *positions* from 2014 to 2020 are already in the model. Its *speeds* come from another instrument on the same satellite and are not.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
