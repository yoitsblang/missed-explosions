# Black holes blow. We never caught one swallowing.

**I looked at 19,040 quasars for gas that falls into the black hole or is blown away from it. In 54 of them helium flies outward. In 4 it stands still. In none does it fall in.**

![Each row is one quasar. The streak is helium gas, sorted by speed](helium.png)

*Each row is the light of one quasar, sorted by the speed of its helium gas. Left and right show two different colors that helium swallows. They were measured separately, and the same track appears in both.*

## The idea in plain words

A quasar shines because a giant black hole eats. Every year it swallows about as much gas as there is in one Sun, often more. So gas must be falling in all the time.

If such gas drifts in front of the light, it leaves a dark line. The color of the line tells how the gas moves. Is it shifted to blue, the gas flies toward us and away from the black hole. Is it shifted to red, the gas moves away from us and into the black hole.

Everybody who studies quasars knows that the blue kind is common. The red kind is a rarity: a handful of cases among hundreds of thousands. I wanted a clean number, with both directions treated exactly alike, and with a test of how much the method misses on each side.

I used **helium** in a special long-lived state. It needs a very strong light nearby, so it is almost certainly the black hole's own gas and not a galaxy somewhere on the way.

## What came out

| | Blown out | At rest (below 300 km/s) | Falling in |
|---|---|---|---|
| Quasars with helium gas, of 19,040 | **54** | 4 | **0** |
| Test: planted fakes that the program found again | 29 % | | 26 % |

The fakes show that the method can see falling gas almost as well as gas that flies out. If the two were equally common, a result of 54 to 0 would be as likely as throwing heads 54 times in a row.

Corrected for what the method misses:

* About **1 in 100** such quasars shows helium being blown away.
* Fewer than **1 in 1,650** shows helium falling in (95 percent confidence).
* So we see it blown out **at least 16 times as often** as falling in.

The gas flies with 300 to 5,300 kilometers per second. The middle value is 1,700. At that speed you would cross the United States in about three seconds.

## Where is the food?

The black hole eats, but we do not see the food. The simplest explanation is a matter of angle. The gas probably comes in flat, along a disk that is hidden behind dust, and only the wind crosses our line of sight. The other possibility is that the falling gas is too thin, too hot or too brief to leave a line. My count cannot tell these apart, but every model of how quasars eat has to fit this number.

## How I know that I am not fooling myself

* **Rules first.** The search rule was written down before the count. The first two versions failed their own controls and were thrown away. The 1,800 quasars used for tuning do not count.
* **Blind reading.** I mixed the 63 finds with 63 false ones, made by searching at wrong colors, and 63 that had just failed. Half of all pictures were mirrored, so that I could not know the direction. I threw out 62 of the 63 false ones and kept 58 of the 63 finds.
* **Two lines.** In 51 of 55 cases both helium lines give the same speed within 250 km/s.
* **The one exception.** One quasar, J045206.35-052254.7, first counted as falling. Its helium turned out to stand still: a neighboring pair of magnesium lines had pulled the measured speed to the red. I noticed this only after the blind reading, so I then measured the helium directly for all 58, in the same way for both directions. Three of the "blown out" ones turned out to be at rest as well.

## Read this before you quote it

* **Falling gas exists.** Others have found it: [Zhou and others 2019](https://arxiv.org/abs/1909.07582) in a small group of quasars, [Shi and others 2016](https://arxiv.org/abs/1608.05487) in one, [Ji, Walton and others 2026](https://arxiv.org/abs/2609.25224) in one that DESI observed, and [Hall and others 2013](https://arxiv.org/abs/1306.2680) saw 17 quasars with red-shifted carbon lines, about 1 in 1,000 of the windy ones. My number says how rare it is in helium, in bright quasars between redshift 0.35 and 1.6.
* The rule asks for a magnesium line at least 15 percent deep with helium at the same speed. Fainter gas is not seen, in either direction.
* The zero point is the calm gas of the galaxy around the black hole (oxygen or neon). Quasars without such a line are not counted.
* Quasars with extreme gas can confuse DESI's program and be missing from its quasar list. The one that gave me the idea, [J2243-1045](../misfits/README.md), is such a case. Its gas seems to fall with 2,000 km/s. It is not in this sample, and it was known to me before, so it does not count.
* That helium absorbs in many windy quasars is known since [Liu and others 2015](https://arxiv.org/abs/1502.00240), who found it in 101. Four of my 58 are in their list. I did not check every other one against all papers.
* I found no earlier blind count of both directions with planted fakes. If you know one, please tell me and I will add it here.

## Check it yourself

The 58 quasars with speeds: [helium_gas.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/falling_gas/helium_gas.csv). Rules, failures and results in the order they were written: [RULES.md](RULES.md). Code, blind answers and the key: [code](code).

Data: DESI Data Release 1, served by NOIRLab's SPARCL.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
