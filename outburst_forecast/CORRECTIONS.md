# Corrections to issue 1

**27 December 2026, 12:10 UT, before the forecast window opens (28 December, 00:00 UT).** A second check of this page, made to find its weak points, found real mistakes. The frozen forecast file is not touched. A corrected forecast, issue 1b, is being computed and will be added as a new file before the window opens, if it passes its own test.

**What was wrong**

1. **One star, two numbers.** The telescope's alert list gives many stars more than one number. I treated them as different stars. 228 of the 1,412 stars in the forecast have at least one more number, and for 44 of them the other number had seen a later outburst than the one I give under "last outburst seen" (for example VZ Pyx and PU CMa). Their chances are too much guesswork. The scoring program looks only at one number and would miss outbursts.
2. **"Every star was forecast by a model that had never seen that star" is not true.** For 21.6 % of the past forecasts the same star was in the training part under its other number.
3. **"Each time only with what could be known on that day" is not true either.** The brightness limit of each star was computed once from all years. In a sample of 565 stars, 227 had a different list of outbursts in August 2022 when only the data up to then were used.
4. **The 14-day chances were cut at 75 %** after I had seen that higher ones came true too rarely. The page did not say so.
5. **Seven objects are not white dwarfs.** The variable-star index marks five as quasars, one as a galaxy core and one as a young star (types such as "CV!QSO").
6. **The rule for the dates (13 of 20) is too easy.** The date ranges are so wide that a random date would often pass.
7. **The scoring date is too early.** The list of pictures becomes public about 61 days after each night, not 45. Issue 1 can be scored from about 30 March 2027, not from 12 March.

**What this means.** Do not rely on the numbers under "Does it work?" in the README until the test has been repeated without these mistakes. The chances themselves may still be useful for the stars with one number. Both issues will be scored, and both results will be shown.

**27 December 2026, 13:15 UT: the corrected forecast is here: [ISSUE_1b.md](ISSUE_1b.md).** The repeated test, without the mistakes above, gives an error 6.5 % smaller than that of the average rate for 14 days and 4.2 % for 30 days. The date ranges held no more often than random dates and were dropped.
