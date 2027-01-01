# A hidden third star: a pair whose eclipses came eight hours early in 1903

**TIC 261380908** (Gaia DR4 6641918605435997312, 19 38 02.0 -54 17 16.7, brightness G 12.5, about 1,760 light-years away, southern sky) is a pair of stars. Every 10.94 days one passes in front of the other and the light drops by a quarter for about six hours. That pair was known (see below). What I found: **the clock does not keep time, and three separate kinds of data say the same reason: a third star that nobody can see directly.**

![The star](star.jpg)

## The idea

If a pair is pulled around by a third star, it is sometimes nearer to us and sometimes farther away. Its light then has a shorter or a longer way, and the eclipses arrive early or late. The clock itself is fine, the distance changes.

## What the data show

![The clock](clock.png)

1. **The TESS satellite, 2019 to 2026.** 21 eclipses, each timed to about half a minute. Against the best straight clock they swing by several minutes, and the main and the second eclipse swing **together**. That is what a changing distance does. (Misfit of a straight clock: chi-square 560 for 10 main eclipses, 294 for 11 second ones.)
2. **The Gaia satellite, 2014 to 2020.** Gaia measured where the star stands in the sky. It does not move in a straight line, it moves in a curve. This is Gaia's own published result (an "acceleration" solution, 24 times its error); I repeated it from the single measurements.
3. **Harvard's glass plates, 1889 to 1989.** Running the satellite clock backwards, the eclipses of about 1903 come **8 hours early**, about 1927 six hours, about 1940 five and a half. On the clearest dark plates (1902, 1905, 1932, 1942) the star is 0.34 to 0.42 mag fainter, while its neighbours on the same plates are normal. The ASAS survey (2000 to 2009) fits in between, 1¼ hours early.

One third star explains all three at once (chi-square 835 for 907 degrees of freedom):

| | All data | Without the old plates and ASAS |
|---|---|---|
| Third star goes round once in | **13.7 ± 0.2 years** | 12.0 ± 0.6 years |
| Eclipses swing by up to | 15.3 ± 0.5 minutes each way | 9.5 ± 1.6 minutes each way |
| Its weight, if the pair weighs 1.86 Suns | 0.58 ± 0.02 Suns | 0.37 ± 0.06 Suns |
| Tilt of its path | 90.1 ± 0.7 degrees, seen from the side | 90.4 ± 0.8 degrees |
| True time between eclipses | 10.93580 days | 10.9358 days |

So it would be a small orange or red star. And because we see its path from the side, it may even pass in front of the pair.

## The forecast, fixed now

[forecast.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_third_star/forecast.csv) lists **all 401 eclipses from 1 January 2027 to the end of 2032**. It was made on 28 December 2026; the date of the commit is the proof. **It will not be changed.** Results go into new files. A small mistake in my TESS times (seconds, not minutes) is explained in [corrections.md](corrections.md).

"Straight clock" means: middle of main eclipse = BJD(TDB) 2459985.54294 + 10.935715 × round.

| Main eclipse in | Late against the straight clock, all data | Without the old data |
|---|---|---|
| July 2027 | 14 minutes | 12 ± 1 |
| July 2028 | 25 | 19 ± 3 |
| July 2029 | 37 | 24 ± 5 |
| July 2030 | 46 | 26 ± 7 |
| July 2031 | 52 | 26 ± 8 |

**How it will be judged.** Right, if well-timed eclipses (error under 3 minutes) of July to December 2028 come 12 to 34 minutes late. **Wrong, if they come within 5 minutes of the straight clock.** Anything else means that this third star has to be calculated anew, and I will say so. From 2029 on the dates also decide between the two columns.

**Extra, much less sure:** the third star should stand in front of the pair around **4 July 2031** (24 April to 15 September). For an extra dip we must see its path from the side to within about 0.06 degrees, and I know the tilt only to 0.7 degrees. If all paths lie in one plane, the chance is about one in fifteen. So probably nothing will happen, but if it does, it would be a rare triple eclipse.

For the next ones, middle of the main eclipse, time at the Earth: 6 July 2027 14:19 UT, 17 July 12:47 UT, 28 July 11:15 UT (Australia). The drop is 0.29 mag for 5½ to 6 hours; a small telescope with a camera can time it.

## What speaks against it, and what is open

- **The two columns do not agree well.** The satellites alone predict that the eclipses of 1903 came 4.0 ± 1.2 hours early, the plates say 8.0 ± 0.6. Same direction, but about three errors apart. Adding the old data makes the joint fit only a little worse (chi-square + 5.7 for 5 more points), so one third star still works. But a further, slower change is possible.
- **Single plates are weak.** Their usual scatter is 0.08 mag. One plate of 1931 is dark at the wrong time (0.25 mag, some neighbours are darker there too), and one of 1938 is almost normal where it should be dark. Only all plates together carry weight. All of them are in [plates.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_third_star/plates.csv), the normal ones too.
- Two stars of similar brightness stand 38 and 65 arcseconds away. On some plates their light may run into this one. TESS pixels are 21 arcseconds wide; Ryan (below) checked in the pixels that the eclipse comes from this star.
- The third star itself has not been seen. Its weight rests on an assumed weight of the pair.
- That Gaia's bent path and the satellite timing agree is weaker proof than it looks. In a later check on five other stars, the path of a *wrong* star could be fitted just as well. The weight rests on the timing, the old plates and the exam below.
- An exam with rules fixed beforehand ([exam_rules.md](exam_rules.md)) has now been run in full, and both halves ended with "no answer". Gaia's 65 single speeds gave 0.98 ± 0.35 times the predicted curve, and 12,415 pictures by ASAS-SN gave eclipses 23 ± 12 minutes early around 2015, where 24 were predicted. Both agree with the third star, but neither is sharp enough to rule out a plain pair: [exam_results.md](exam_results.md).

## Who found what

- **The pair:** listed as an eclipsing pair by [Kostov and others 2025](https://arxiv.org/abs/2506.05631), by Qiang and others 2025 (ApJ 984, 49), in the tables of [Snowstar38](https://github.com/Snowstar38), and studied by [Thomas Ryan, November 2026](https://zenodo.org/records/24357977), whose paper gives the same period from ten eclipses, with a leftover scatter of 1.9 minutes. The paper does not remark on it. With my times it is the swing shown above. Gaia measured the speed of the brighter star.
- **The bend in the path:** Gaia DR4 (ESA).
- **New here:** the late and early eclipses, the plates, the joint path of the third star, and the forecast. I looked for this star in the lists of triple stars that came out in November and December 2026 (among them [this one with 2,432 candidates](https://zenodo.org/records/25668010)) and did not find it. "I did not find it" is not a proof that nobody has it. One new list ([Zenodo 25662858](https://zenodo.org/records/25662858)) is not open yet.

## Files

[eclipse_times.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_third_star/eclipse_times.csv) (the 21 TESS eclipses), [plates.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_third_star/plates.csv) (every usable plate within 12 hours of a calculated eclipse), [forecast.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_third_star/forecast.csv), [code](code).

## Sources

TESS pictures from MAST (TESScut, Brasseur and others 2019). Gaia DR4 (ESA/Gaia/DPAC). ASAS (Pojmański 1997). Photo: Digitized Sky Survey 2 (STScI, through CDS Strasbourg). *This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool.*

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
