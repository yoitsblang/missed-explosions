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

## A check with radio telescopes: the flicker tells where the dot should be
Radio telescopes linked across the Earth measure the place of the bright core of a jet to a fraction of a thousandth of an arcsecond. If the light that flickers sits at that core, then the way the dot moves when the black hole flickers tells how far the dot should be from the core. No radio position goes into that prediction, so it can be tested.

![Predicted and measured place of the dot for the 12 strongest cases](radio_check.png)

- **The direction fits.** In 173 black holes with a clear shift and good positions, 64 predictions point within 30 degrees of the measured offset; by chance it would be 29. None of 20,000 shuffled tries was as good. It stays that way when every black hole is first turned so that all jets point the same way. So the flicker says more than the jet direction alone.
- **The stronger the shift, the better.** Within 30 degrees of the jet go 26 % of the weakest clear shifts (2 to 2.5 errors), 34 % at 2.5 to 3, 40 % at 3 to 3.5, 5 of 8 at 3.5 to 4, and 9 of the 12 above 4.
- **Single black holes.** Of those 12, eight passed every check: J0654+4247, J0141+3923, J1423+5055, J0957+5522, J1518+0613, J0806+5931, J1332+0200 and J2215+2902. The checks: even and odd visits agree, early and late years agree, the second program sees the shift too, no neighbor within 3 arcseconds, and none of 20 scrambled runs is as strong. The other four are in the picture with the check they failed.
- **The size does not fit in general.** I had predicted a ratio of 1 between the measured offset and the predicted one for the shifts above 3 errors. It came out as 0.27 (95 % range 0.06 to 0.69). That choice favors shifts that look too big by luck, so I added a fairer test afterwards, with all 1,095 black holes that have good positions: the flicker accounts for **0.21 ± 0.05** of the measured offset. The control, turned sideways, gives 0.00 ± 0.02. So the flicker does predict the offset, but the simple picture with all the flickering at the core is not enough. For most of them something else must add to it.
- **One runs backwards.** When J0806+5931 fades, its dot moves toward the radio core, not away from it. That would fit flares out in the jet. See the next section.
- **How much of this is luck?** With all scan angles scrambled, 12 times for each of the 1,507 black holes, luck makes 0.4 shifts above 4 errors. The real data have 12. Above 3 errors it is 9 against 50.

## J0806+5931: flares out in the jet? (strong candidate)
![Radio map of the jet with Gaia's dot and the place of the flares, and the place of the dot against brightness](j0806.png)

If the flickering light sits in one place, the moving dot tells where: 4.5 ± 0.6 thousandths of an arcsecond from the radio core, at 326 degrees. I worked that out first. Then I fixed what a radio map would have to show, and only then opened the public maps. There is a bright knot in the jet right there: at 4.2, 4.3 and 4.7 thousandths of an arcsecond and 325 to 327 degrees in the three sharpest maps (2017, 2018, 2024). Five of the seven maps I checked show light at that place. A short one from 2017 and one from 2021 do not.

What speaks for it:
- The brighter it gets, the closer the dot is to the knot, from the lowest of four brightness levels to the highest.
- None of 1,500 scrambled runs of this black hole is as strong as the real data (4.4 errors).
- The chance that luck makes such a shift somewhere among the 1,507, and against its jet, is about 1 in 70.

What speaks against calling it proven:
- If the dot may also drift steadily, the shift drops from 4.4 to 2.96 errors. I had asked for 3. The flares then come out at 4.4 ± 0.7, still at the knot, but 14 of 1,000 scrambled runs are as strong.
- It rests on 83 visits and mostly on one long fading from 2017 to 2019.
- A radio position can be pulled a little toward a bright knot. That would move Gaia's dot and the flares by the same amount on this map.

What would settle it: a sharp radio map during the next flare, to see if the knot brightens too. In the nearby galaxy M87, a knot far out in the jet has flared like that ([HST-1](https://arxiv.org/abs/astro-ph/0511755)), so such things exist.

**A prediction, written down now.** The data I used end in January 2020, when it was faint. In the [ZTF](https://irsa.ipac.caltech.edu/Missions/ztf.html) survey it has been getting brighter since the end of 2022, with a peak in early 2025. Gaia's next release will cover that. If the flares come from the knot, the dot will then sit about 2.9 thousandths of an arcsecond from the core. If they come from the core, it will be about 1.4. The rules are in [prediction_j0806.md](prediction_j0806.md).

## Where the effect comes from
The second sample has two parts, and they do not look the same:

| Second test | along the jet | across the jet |
|---|---|---|
| 690 fainter ones that flicker strongly | 0.236 ± 0.036 | -0.023 ± 0.036 |
| 486 brighter ones that flicker only a little | 0.019 ± 0.036 | 0.033 ± 0.036 |

So the result comes from the ones that flicker strongly. In the calm ones I see nothing.

## What was known
- **The effect itself is not my discovery.** In spring 2026 [a study](https://arxiv.org/abs/2603.26662) showed it for 74 blazars from their average motion over years. Its authors wrote that single visits from the new Gaia release would allow a direct test. This is such a test, with 1,507 objects that were not picked by their motion.
- The same study worked out from averages that most flares sit close to the radio core, and asked for the test with single visits. The idea of the radio check comes from there. That Gaia's dots tend to sit along the jet as seen from the radio core has been known [since 2017](https://arxiv.org/abs/1611.02632).
- Another [study of the new data](https://arxiv.org/abs/2612.07042) looked at slow drifts of 3,113 such objects, not at the link with their brightness.
- I found no earlier test visit by visit (last looked on 31 December 2026). If you know one, please open an issue.

## How it was tested
- **The rules came first.** For the second test they were fixed on the evening of 30 December, before the list was even made: the same program as in the first test, run once, a shift along the jet of more than 3 errors, nothing across it, and a better match with the jets than 99 % of swapped jets. One of the 1,177 objects could not be loaded.
- **A second way.** A separate program with another way of measuring the shift finds 0.115 ± 0.024 per magnitude of fading along the jet and 0.009 ± 0.024 across it. Without the ten strongest it is still 0.083 ± 0.024. In the first test this program gave 0.089 ± 0.032, and 0.053 ± 0.033 without the ten strongest.
- **A control that was not empty at first.** With the scan directions of the visits shuffled, the shift should be gone. In the second test the numbers were small (0.033 ± 0.025), but the directions still leaned towards the jets a little. The reason: this control swaps only visits of similar brightness. Those often lie close together in time and have nearly the same scan direction, so about 28 % of a real shift survives. That predicts 0.036, and 20 such shuffles give 0.038 on average. When all visits are swapped, it is 0.010 ± 0.004, of which 0.004 is expected.

## What this does not show
- **It is mostly an average.** Eight single black holes stand on their own (see above). For most of the others the shift is not proven.
- **Not all of them obey.** 18 of the 166 go the opposite way, 8 of the 56 in the first test. That is no more than chance gives.
- **94 were matched to the wrong radio source**, because the list of jets gives only rough positions: 7 of the 331 and 87 of the 1,176. The radio positions showed which. They are still in the numbers above, as the rules said; without them the shift along the jet is the same, 0.129 ± 0.020.
- The Gaia list of flickering black holes seems to leave out objects with untidy dots. So the strongest movers may be missing here.
- It does not say how far out the steady glow sits. The shift is a lower limit.

Values for each object: [jets.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/jets_that_flicker/jets.csv) (first test), [jets_second.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/jets_that_flicker/jets_second.csv) (second test), [radio_check.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/jets_that_flicker/radio_check.csv) (predicted and measured offsets from the radio core).

*Data: ESA/Gaia/DPAC (Gaia DR4); jet directions from [Plavin, Kovalev and Pushkarev 2022](https://arxiv.org/abs/2203.13750); radio maps of J0806+5931 from the [Astrogeo VLBI image database](http://astrogeo.org/vlbi_images/) (maps by Leonid Petrov and Alexander Pushkarev); radio positions from the [Radio Fundamental Catalog](https://doi.org/10.3847/1538-4365/ad8c36) (Petrov and Kovalev 2025, release rfc_2026d). 30 and 31 December 2026.*
