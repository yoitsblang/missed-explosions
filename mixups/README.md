# The spectrum of mistakes

**How people, a computer program and a neural network get lost in the universe, and why they get lost in the same places.**

![Three glowing spectra made of wrong distances](mistakes.png)

## The idea in plain words

We know how far away a quasar is from the colors of its light. Every element shines in its own exact colors. The expanding universe stretches those colors toward red, and the amount of stretching gives the distance.

This only works if you recognize the element. If you see one bright line and think "hydrogen" when it is really carbon, you put the quasar in the wrong place. You are not off by a random amount. You are off by an exact factor, which depends only on the two elements: the true color of carbon divided by the true color of hydrogen.

So a wrong distance keeps a fingerprint of the mix-up. I collected thousands of wrong distances and drew them the way astronomers draw the light of a star. The result looks like the light of a glowing gas. Every spike is one element mistaken for another.

## What came out

| Who read the light | Wrong distances | Sitting exactly on a pair of two elements | If the wrong values are shuffled |
|---|---|---|---|
| People, in old surveys | 261 | 87 % | 56 % |
| A classic computer program | 5,449 | 62 % | 33 % |
| A neural network | 733 | 56 % | 35 % |

**All three have the same tallest spike: carbon taken for the bright blue blend of hydrogen and nitrogen.** (Hydrogen at 1216 and nitrogen at 1240 angstroms are only 2 percent apart and usually run together. People and the program land on the hydrogen side, the neural network on the nitrogen side.) People looking at glass plates decades ago and a neural network trained on hundreds of thousands of quasars trip over the same stone.

I had predicted the opposite for the program. Next to that hydrogen line the light drops off like a cliff, and I thought a program would check for the cliff. The prediction was wrong.

## Why the same places?

The three brightest ultraviolet lines of a quasar stand on a ladder with almost equal steps: 1216, 1549 and 1909 angstroms, each about a quarter longer than the one before. If you stand one rung off, you still see a ladder that nearly fits.

I tested this with 120,000 simulated quasars and a reader who knows nothing except what the average quasar looks like. This reader's mistakes line up with the real ones much better than chance: rank correlation 0.54 with the program and 0.62 with the neural network, where shuffled labels stay below about 0.20 in 95 of 100 tries.

It does not explain everything. In the simulation, "carbon taken for hydrogen" came only seventh. I then tested whether gas blowing out of the quasar disguises carbon as hydrogen, because this gas cuts a false cliff into the light. Such gas is 2.2 times more common among those mix-ups. I had asked for a factor of 3 before looking, so this test counts as failed. The favourite mistake is still partly a riddle.

## What it is good for

If a published distance comes from a single line, the fingerprint gives a short list of the other places where the quasar could really be. One look at another color settles it. A striking case is **OX 036**, listed at a redshift of 1.941. Its light, taken by the Sloan survey in 2022, shows a redshift of 0.589. OX 036 is one of the 261 wrong distances on the page [quasar_distances](../quasar_distances/README.md).

## Read this before you quote it

* Experts know that lines get confused, and that it is the main way to get a wrong quasar distance. The authors of the neural network, [Busca and Balland 2018](https://arxiv.org/abs/1808.09955), name line confusion as the problem they set out to solve, and report that it dropped below 0.2 percent. What I found nowhere is this picture: people, program and neural network side by side, with a count per pair of elements. If you know an earlier one, please tell me and I will credit it here.
* "Wrong" for the two computers means: more than 5 percent away from what a person said after a confident look (Z_CONF = 3 in the Sloan catalogue DR16Q). A few of those people may be wrong too.
* 5,449 of 314,844 and 733 of 311,357 are not general error rates. Difficult quasars were sent to people more often than easy ones.
* The 261 of the people come from my own list of corrected distances. That list holds only quasars bright enough to be checked, and the readers worked with much poorer light than the computers. So compare the places of the spikes, not their total number.
* The width that counts as "on a pair" is 0.6 percent for the computers and 1.2 percent for the old surveys. The ten lines and both widths were fixed before the count for the computers. For the people's list I had already seen the spikes.
* Two different carbon lines can be mistaken for magnesium, and two different hydrogen lines can be involved. That is why some labels appear twice.

## The tables

* **[misread_distances.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/mixups/misread_distances.csv)**: all 6,443 wrong distances, one per row: who read it, name, position, Sloan plate-date-fiber, right redshift, redshift that was read, the factor between them, and the two elements that were mixed up (empty if it sits on no pair).
* **[mixup_counts.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/mixups/mixup_counts.csv)**: how often each pair of elements was mixed up, for people, program and neural network.

An object that both the program and the neural network got wrong has two rows. The right redshift is a person's confident look (Sloan) or the corrected value from [quasar_distances](../quasar_distances/README.md).

**Corrected 31 December 2026:** until today this page linked only the programs and no table. A reader pointed that out, thank you. While making the tables I also brought the count of the people's mistakes up to date (261, before 214) and made the sentence about the tallest spike more exact.

## Check it yourself

All data are public. The programs are in [code](code); `table.py` makes the two tables. `get.py` loads the two Sloan lists, `pairs.py` counts, `avg.py` and `sim.py` run the simulation, `bal.py` and `bal2.py` test the gas, `draw.py` makes the picture. The questions, forecasts and failures, in the order they were written, are in [RULES.md](RULES.md).

Data: Sloan Digital Sky Survey DR16Q ([Lyke and others 2020](https://arxiv.org/abs/2007.09001)), served by SkyServer DR20. Average quasar: the templates of the DESI program [Redrock](https://github.com/desihub/redrock-templates). Old distances: the surveys named in [quasar_distances](../quasar_distances/README.md), collected in the Million Quasars catalogue by Eric Flesch.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
