# Does dark matter glow?

Nobody knows what dark matter is made of. One idea: very light particles, called axions or axion-like particles. A few of them would fall apart all the time, and each one would turn into two particles of light. All that light would have one exact color, given by the weight of the particle.

We live inside the Milky Way's big ball of dark matter. So such a glow would come from every direction, and about five times stronger from near the middle of the Milky Way than from the opposite side. That is a pattern one can look for.

**Result: we found no glow.** I compared 7,731 star-free pieces of sky, in 400 test colors of infrared light, with the shape such a glow must have. Nothing stands out.

![The real sky, the same sky with a made-up glow, and the limits](dark_glow.jpg)

*Top left: the real sky at one color, after sunlit dust, starlight and everything else known is taken off. Only small random leftovers remain. Top right: the same sky, but I added the strongest dark matter glow that old stars would still allow. It would have been easy to see. Bottom: how weak the link between dark matter and light must be. Everything above the orange line is ruled out by this test.*

## In numbers

| | |
|---|---|
| Sky used | 7,731 tiles of 1.8 degrees, everything more than 20 degrees from the Milky Way's plane |
| Colors | 0.75 to 5.0 micrometers, particle masses 0.5 to 3.3 electronvolts |
| Strongest bump away from known lines | 2.8 times the usual scatter, at 3.65 micrometers. The rule fixed before asked for 4.75 |
| Limit on the link to light (95 % sure) | typically 3.5 x 10^-11 per GeV, best 1.3 x 10^-11 at 1.43 micrometers |

The full table is in [limit.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/dark_glow/limit.csv); the grey dashed line in the picture is the limit from old stars. It holds if these particles make up all of the dark matter.

## How I kept myself honest

- The method was built only with **false** halos, turned to places in the sky where there is none. The true direction stayed sealed until the rules were written down.
- I added made-up glows to the data. They came back at 98 % of their true strength.
- The true halo was compared twice: once with the first half of the sky, once at the end with all of it. Both times nothing.
- Twice as much sky did not make the limit better. So what is left are real small structures of the sky and the telescope, not chance noise. More data of the same kind will not help much.

## This is not the sharpest test, and it is not the first

- **Hainje, Pinetti and Hogg, November 2026** ([paper](https://arxiv.org/abs/2611.13090)) were the first to look for this glow with SPHEREx, in two small deep fields. They found none either. They wrote that a comparison with the shape of the halo over the whole sky was still to be done. That is what this page does.
- **Pinetti 2025** ([paper](https://arxiv.org/abs/2503.11753)) used the Webb telescope and small patches of sky. At these masses that limit is roughly 30 to 100 times deeper than mine.
- The first calculation of what SPHEREx could see: Regis, Taoso and Terol Calvo ([paper](https://arxiv.org/abs/2412.12286)).
- What is new here is only the question asked of the whole sky: does any color follow the shape of the dark matter halo? Webb cannot ask that, because it sees only tiny patches.
- The line of the old stars: Dolan, Hiskens and Volkas 2022 ([paper](https://arxiv.org/abs/2207.03102)). Other limits were taken from the collection AxionLimits by Ciaran O'Hare.

Data: SPHEREx Data Release 1 (NASA, Caltech, IPAC). Dust map: Schlegel, Finkbeiner and Davis 1998.

Rules, written before the look, with all results and mistakes: [RULES](code/RULES.md). Programs: [code](code).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
