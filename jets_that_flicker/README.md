# When a black hole fades, its dot of light slides along its jet

Many big black holes shoot out a thin jet. Radio telescopes can see which way it points. For the Gaia satellite the whole thing is only one dot of light, and that dot flickers.

If the flickering part sits close to the black hole and a steady glow sits farther out in the jet, then the dot should slide **along the jet** whenever the flickering part gets fainter. I looked for that in the measurements of single visits, which Gaia published for the first time in December 2026.

![Where the dot goes when the black hole fades](jets.png)

## The result
| 331 black holes with a known jet direction | along the jet | across the jet |
|---|---|---|
| Shift of the dot when the light fades (thousandths of an arcsecond) | **0.128 ± 0.031** | 0.005 ± 0.031 |
| The same, if the dot may also drift freely | 0.156 ± 0.038 | -0.003 ± 0.038 |
| The same with shuffled scan directions | 0.031 ± 0.031 | -0.011 ± 0.031 |

- In 56 of them the shift is clear enough (more than 2 errors) to give it a direction. **24 of these 56 go within 30 degrees of the jet.** By chance it would be 9.
- With the jets shuffled between the black holes, the match was as good in 1 of 10,000 tries.
- The shift is tiny. Seen from the Earth, it is like something on the Moon moving by about 24 centimetres.

## What was known
- **The effect itself is not my discovery.** In spring 2026 [a study](https://arxiv.org/abs/2603.26662) showed it for 74 blazars from their average motion over years. Its authors wrote that single visits from the new Gaia release would allow a direct test. This is such a test, with 331 objects that were not picked by their motion.
- Another [study of the new data](https://arxiv.org/abs/2612.07042) looked at slow drifts of 3,113 such objects, not at the link with their brightness.
- I found no earlier test visit by visit. If you know one, please open an issue.

## How it was tested
- **The rules came first.** The sample, the test and the limit for a claim (chance below 1 in 1,000, and nothing across the jet) were written down before the test. Two of the 331 had already gone through an earlier automatic check that looked for something else and found nothing; without them the result is the same. The object that gave me the idea, B2 2244+31, is not one of the 331.
- **A second way.** A separate program with another way of measuring the shift finds 0.089 ± 0.032 per magnitude of fading along the jet and -0.014 ± 0.032 across it. 198 of 331 go the right way along the jet; by chance it would be about 166. That points the same way, but weaker. Of the objects that are clear on their own there, 22 go along the jet and 14 against it.

## What this does not show
- **It is an average.** For single black holes the shift is mostly not proven. Leaving out the ten that push hardest in the second program lowers it to 0.053 ± 0.033.
- **Not all of them obey.** 8 of the 56 go the opposite way, about what chance gives.
- **About 9 of the 331 are probably matched to the wrong radio source**, because the list of jets gives only rough positions. That can only weaken the result.
- The Gaia list of flickering black holes seems to leave out objects with untidy dots. So the strongest movers may be missing here.
- It does not say how far out the steady glow sits. The shift is a lower limit.

Values for all 331: [jets.csv](jets.csv).

*Data: ESA/Gaia/DPAC (Gaia DR4); jet directions from [Plavin, Kovalev and Pushkarev 2022](https://arxiv.org/abs/2203.13750). 30 December 2026.*
