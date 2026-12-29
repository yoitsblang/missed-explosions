# Do supernovae get lost at Christmas? Rules, written 29 Dec 2026, 10:49 ET, before any count

**Idea.** Stars explode on any date. Robots find the new lights every clear night, but people have to point a bigger telescope at them and spread their light to say what exploded. People have holidays, weekends and bright moonlight. So the share of new lights that ever get a type should depend on the calendar, and that share is a direct measure of how many explosions we lose for human reasons.

**Earlier work looked for** on 29 Dec 2026 (web, arXiv, Zenodo, Skydex): nothing on the calendar of supernova types. Known: the Bright Transient Survey counts how complete its types are by brightness (Fremling 2020, Perley 2020).

**Data.** The full public list of the official register (Transient Name Server), copy of 26 Dec 2026. Only discovery date, brightness at discovery, type and reporting group are used.

**Sample, fixed.** Discovery date 1 Jan 2016 to 31 Oct 2026, brightness at discovery 19.0 or brighter, first report within 30 days of discovery. "Typed" = the register gives any type.

**Question 1, Christmas.** Window: discovered 15 December to 1 January (18 nights). Compared with the same 18-night window moved to start on every other date between 1 October and 28 February that does not overlap it, within the same winter (so weather, season and the growth of the surveys cancel). Measure: typed share in the window divided by the typed share of the rest of that winter, combined over the ten winters 2016/17 to 2025/26 (sum of expected against sum of observed). Chance: the same measure for all moved windows; and a bootstrap over the ten winters.
- *Yes* if the Christmas window is the lowest of all non-overlapping positions and the bootstrap puts 95 percent below 1. *No* if it lies in the middle half. Otherwise open.

**Question 2, the Moon.** Typed share against the Moon's phase on the discovery night, in 8 bins, for 2019 to 2026 and brightness 17 to 19. Measure: amplitude of the best sine wave over the 29.53-day cycle; chance from 2,000 shuffles of whole months (cyclic shifts of the phase, a random one for each year).

**Question 3, the weekend.** Typed share by weekday of discovery, 2019 to 2026. Test: chi-square against equal shares, and the same with 6-day and 8-day "weeks" as controls.

**Forecasts written now.** Christmas: share 15 to 25 percent lower than the rest of the winter. Moon: effect of 5 to 10 percent, lowest for lights found just before full Moon. Weekend: less than 3 percent, not significant.

**Prediction for this Christmas.** From the ten winters I will write down, before the end of today, the typed share expected on 1 March 2027 for lights discovered 15 December 2026 to 1 January 2027, with a 90 percent range.

## Results, 29 Dec 2026, 10:53 ET
- 47,965 lights in the sample, 22 percent typed.
- **Christmas: no gap.** 529 typed, 493.2 expected, ratio 1.073, bootstrap 95 percent 0.89 to 1.29. 77 percent of the moved windows are lower. By the rule "open", but a loss of more than 11 percent is excluded at 97.5 percent. My forecast (15 to 25 percent lower) was wrong.
- **Moon and typing:** amplitude 0.097, chance 0.066 (32,392 lights): not significant. My forecast had the wrong direction as well.
- **Weekend:** chi-square 11.8, p 0.067; the 8-day control week gives p 0.026. So no effect of the real week.

## Not planned, found while looking: the Moon in the discovery dates themselves
- All 212,017 lights with a brightness, 1 Jan 2016 to 20 Dec 2026. Discoveries per night against a 20-night smooth curve fall to 0.44 (fainter than 19.5: 0.30) in the tenth of the cycle before full Moon and rise to 1.41 (1.55) about ten days after it.
- Per full Moon since 2018: nights "full Moon minus 5" to "full Moon" against the 30 nights around: median 0.52; below 0.8 in 100 of 111. Fake moons with cycles of 25.3, 27.0, 33.7 and 36.1 days: median 0.94 to 0.98, below 0.8 in 32 to 36 percent.
- That moonlight hinders the search is known to everybody who does it. New is only the picture and the count.
- The largest exception, 30 June 2026 (1.87): on 26 and 27 June, 992 of 1,081 lights came from alerts of the Rubin telescope.

## Predictions, written 29 Dec 2026, 10:53 ET, scored with the register's list of 15 March 2027
1. Full Moon of 22 January 2027: lights per night discovered 17 to 22 January, divided by the lights per night of 8 January to 6 February, is below 0.8 (90 percent sure). Best guess 0.5.
2. Full Moon of 21 February 2027: the same for 16 to 21 February against 7 February to 8 March: below 0.8 (90 percent sure). Best guess 0.5.
3. Christmas 2026: of the lights discovered 15 December 2026 to 1 January 2027 at brightness 19.0 or brighter, 24 percent have a type on 15 March 2027 (90 percent range 15 to 35), and the ratio to the rest of the winter (1 October to 28 February) lies between 0.75 and 1.40.
