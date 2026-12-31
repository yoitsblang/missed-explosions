# When a black hole fades, its dot of light slides along its jet

Many big black holes shoot out a thin jet. Radio telescopes can see which way it points. For the Gaia satellite the whole thing is only one dot of light, and that dot flickers.

If the flickering part sits close to the black hole and a steady glow sits farther out in the jet, then the dot should slide **along the jet** whenever the flickering part gets fainter. I looked for that in the measurements of single visits, which Gaia published for the first time in December 2026.

**31 December 2026: the second test is in, and the result holds.** I had set aside 1,176 other black holes that were never used before, and wrote down what would count as a yes before asking for their data. All the conditions were met.

![Where the dot goes when the black hole fades](jets.png)

## The result
| Shift of the dot when the light fades (thousandths of an arcsecond) | along the jet | across the jet |
|---|---|---|
| First test, 331 black holes | **0.128 ± 0.031** | 0.005 ± 0.031 |
| Second test, 1,176 others | **0.130 ± 0.025** | 0.005 ± 0.026 |
| Both together, 1,507 | **0.129 ± 0.020** | 0.005 ± 0.020 |
| Second test, if the dot may also drift freely | 0.137 ± 0.032 | 0.015 ± 0.033 |

- In 166 of the 1,176 the shift is clear enough (more than 2 errors) to give it a direction. **51 of these 166 go within 30 degrees of the jet.** By chance it would be 28. In the first test it was 24 of 56, by chance 9.
- With the jets swapped between the 1,176 black holes, none of 20,000 tries gave a shift as large.
- The shift is tiny. Seen from the Earth, it is like something on the Moon moving by about 24 centimetres.

## Where the effect comes from
The second sample has two parts, and they do not look the same:

| Second test | along the jet | across the jet |
|---|---|---|
| 690 fainter ones that flicker strongly | 0.236 ± 0.036 | -0.023 ± 0.036 |
| 486 brighter ones that flicker only a little | 0.019 ± 0.036 | 0.033 ± 0.036 |

So the result comes from the ones that flicker strongly. In the calm ones I see nothing.

## What was known
- **The effect itself is not my discovery.** In spring 2026 [a study](https://arxiv.org/abs/2603.26662) showed it for 74 blazars from their average motion over years. Its authors wrote that single visits from the new Gaia release would allow a direct test. This is such a test, with 1,507 objects that were not picked by their motion.
- Another [study of the new data](https://arxiv.org/abs/2612.07042) looked at slow drifts of 3,113 such objects, not at the link with their brightness.
- I found no earlier test visit by visit (last looked on 31 December 2026). If you know one, please open an issue.

## How it was tested
- **The rules came first.** For the second test they were fixed on the evening of 30 December, before the list was even made: the same program as in the first test, run once, a shift along the jet of more than 3 errors, nothing across it, and a better match with the jets than 99 % of swapped jets. One of the 1,177 objects could not be loaded.
- **A second way.** A separate program with another way of measuring the shift finds 0.115 ± 0.024 per magnitude of fading along the jet and 0.009 ± 0.024 across it. Without the ten strongest it is still 0.083 ± 0.024. In the first test this program gave 0.089 ± 0.032, and 0.053 ± 0.033 without the ten strongest.
- **A control that was not empty at first.** With the scan directions of the visits shuffled, the shift should be gone. In the second test the numbers were small (0.033 ± 0.025), but the directions still leaned towards the jets a little. The reason: this control swaps only visits of similar brightness. Those often lie close together in time and have nearly the same scan direction, so about 28 % of a real shift survives. That predicts 0.036, and 20 such shuffles give 0.038 on average. When all visits are swapped, it is 0.010 ± 0.004, of which 0.004 is expected.

## What this does not show
- **It is an average.** For single black holes the shift is mostly not proven.
- **Not all of them obey.** 18 of the 166 go the opposite way, 8 of the 56 in the first test. That is no more than chance gives.
- **Some are probably matched to the wrong radio source**, because the list of jets gives only rough positions: about 9 of the 331 and about 98 of the 1,176. That can only weaken the result.
- The Gaia list of flickering black holes seems to leave out objects with untidy dots. So the strongest movers may be missing here.
- It does not say how far out the steady glow sits. The shift is a lower limit.

Values for each object: [jets.csv](jets.csv) (first test), [jets_second.csv](jets_second.csv) (second test).

*Data: ESA/Gaia/DPAC (Gaia DR4); jet directions from [Plavin, Kovalev and Pushkarev 2022](https://arxiv.org/abs/2203.13750). 30 and 31 December 2026.*
