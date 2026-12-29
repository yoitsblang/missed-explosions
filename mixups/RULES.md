# MIX-UPS: how people and computers get lost in the universe

## 29 Dec 2026, 09:25 ET: question and rules
A quasar's distance is read from colored lines. Every line belongs to one element. If somebody sees one line and gives it the wrong name, the distance is wrong by an exact factor: (1+z_wrong)/(1+z_right) = true color / assumed color. So each mistake carries a fingerprint that says which element was taken for which.
**Already seen (not a prediction):** in my own list of 261 wrong published distances (page quasar_distances) the factors pile up in sharp spikes. 87 percent lie within 1.2 percent of a pair of the ten strongest lines, 55 percent if the old values are shuffled. Most common: carbon (C IV) taken for hydrogen (Lyman alpha).
**Questions:** 1. Do computers make the same mix-ups as people? 2. Which pairs? 3. Can the fingerprint alone say what a distance should have been, before any new light is taken?
**Data for the computer:** the Sloan catalogue DR16Q (Lyke and others 2020) keeps two distances for the same quasar: Z_PIPE (computer) and Z_VI (a person looked). I use those with a confident look (Z_CONF = 3 where given) and a factor that differs by more than 5 percent.
**Lines used (fixed):** Ly-a 1215.67, N V 1240, Si IV 1398, C IV 1549, C III] 1908.7, Mg II 2799, [O II] 3728, H-beta 4862.7, [O III] 5008, H-alpha 6564.6.
**Width:** 0.6 percent for Sloan, 1.2 percent for the old prism plates.
**My predictions before I count:** at least 60 percent of the computer's mistakes lie on a line pair (shuffled: under 40 percent). The computer's favourite is not "carbon taken for hydrogen", because Lyman alpha has a cliff on its blue side that a computer checks.
**Test of question 3 (forecast):** for quasars with a published distance that comes from one line, the fingerprint gives a short list of other possible distances. SPHEREx then has to find hydrogen at one of them. To be written in detail before any new infrared light is taken.

## 29 Dec 2026, 09:27 ET: first count
314,844 quasars with a confident look by a person. The classic program is off by more than 5 percent for 5,449, the neural network (QuasarNET) for 733 of 311,357.
On a line pair (0.6 percent): program 62.4 percent (shuffled 33.4), network 56.1 (34.5). People's old surveys 86.6 percent (55.4, width 1.2 percent).
**Forecast 1 held** (62.4 is above 60, shuffled below 40). **Forecast 2 failed:** the program's favourite is exactly "carbon taken for hydrogen" (C IV for Lyman alpha 981 times, and 312 times for N V next to it), the same as in people's surveys. Second: magnesium taken for hydrogen (779).

## Idea: the ladder (written before the simulation)
The three brightest ultraviolet lines stand at 1216, 1549 and 1909. The steps between them are almost the same: x 1.274 and x 1.232. Whoever is one rung off still sees a ladder that nearly fits. If this is the reason, then a reader who knows nothing but the average quasar must make the same mistakes.
**Simulation:** average quasar spectrum (Vanden Berk and others 2001), smooth part removed, put at the true redshifts of the Sloan sample, seen from 3,650 to 10,000 A, white noise added so that about 5 percent go wrong, compared with the same average quasar at every redshift from 0.05 to 5. The wrong answers are counted per line pair.
**Forecasts:** a) the most frequent pair in the simulation is C IV for Lyman alpha / N V. b) rank correlation between simulated and real counts of the program over all line pairs that occur is above 0.5. c) shuffled labels give below 0.3 in 95 of 100 cases.
If a) or b) fails the ladder idea is wrong or incomplete, and I say so.

## 29 Dec 2026, 09:29 ET: result of the simulation
120,000 simulated quasars, 4.6 percent wrong, 55 percent of those on a line pair. Rank correlation with the real mistakes: program 0.54 (shuffled: below 0.20 in 95 of 100), neural network 0.62, people 0.40. **Forecast b held. Forecast a failed:** in the simulation carbon for hydrogen is only seventh (101 of 5,538), in reality it is the program's favourite. So the average quasar explains the general pattern, but not the favourite.

## New idea: the disguise (written before looking)
On its blue side Lyman alpha has a cliff: hydrogen between the galaxies swallows the light there. An ordinary carbon line has no cliff. But some quasars blow gas toward us (broad absorption lines), and this gas cuts out the light just on the blue side of carbon. Then carbon looks like hydrogen with its cliff.
**Test:** DR16Q gives a probability for such gas (BAL_PROB). Among quasars whose carbon was taken for hydrogen (Lyman alpha or N V) the share with BAL_PROB above 0.75 must be at least 3 times higher than among quasars of the same redshift (within 0.05) and same i magnitude (within 0.25) that the program read right. **Second test:** the neural network's mistakes of the same kind, if there are at least 20. **Counter-test:** for a mix-up without a cliff (carbon for magnesium, C III] for magnesium) the excess must be clearly smaller.

## Result of the disguise test (computed 29 Dec 2026, 09:30 ET, written down 29 Dec 2026, 09:42 ET)
**Failed as I had set it.** Blowing gas (BAL_PROB above 0.75): 59 percent among the quasars whose carbon was taken for hydrogen, 27.3 percent expected for the same distance and brightness. Factor 2.2, I had asked for 3. Wrong distances on no line pair at all show 1.9, so the gas confuses the program in general. The neural network's mistakes of this kind: 1.3.
**Looked at afterwards (not a test):** with strong gas only (BI above 500) the share is 19 percent against 5.7 expected, factor 3.3 for carbon taken for hydrogen, 1.0 for the other pairs, 3.0 for mistakes on no pair. The disguise is part of the story, but it does not explain the favourite.
**Correction:** the average quasar in the simulation is not the one of Vanden Berk and others 2001, as written above. That table was not available where I looked. I used the average quasar of the public DESI program Redrock (templates QSO-HIZ v1.2 and QSO-LOZ v1.1).
**"People" group:** 214 of my 261 wrong distances were read by people. The others come from newer automatic surveys (LAMOST, 2QZ, 6dF) and are left out. On a line pair: 86.0 percent, shuffled 55.6.
