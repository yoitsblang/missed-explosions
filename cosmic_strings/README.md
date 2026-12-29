# Is there a crack in space? A search for cosmic strings with Euclid

**Answer: none found.** On 1,966 square degrees of sky, about a twentieth of the whole, no line of double galaxies stands out from chance.

![What a cosmic string would do](string_simulated.jpg)

## The idea

Many theories of the first moments after the Big Bang say that hair-thin, enormously heavy threads may be left over from it: cosmic strings. Think of cracks in ice. Nobody has ever seen one.

A string cannot be seen itself, but it would bend space in a way that nothing else does. Every galaxy exactly behind it would be seen twice: two equal copies side by side, not stretched and not curved. And because a string is long, there would be a whole line of such twins across the sky, all with their gap pointing the same way.

## Who was first

- [Morganson and others 2010](https://arxiv.org/abs/0908.0602) searched 4.5 square degrees of Hubble pictures, [Christiansen and others 2011](https://arxiv.org/abs/1008.0426) 1.6 square degrees (the COSMOS field). Both found nothing.
- **The first limit from Euclid is by [Brian Jordan](https://github.com/macrogrants/skydex/pull/3100), 23 December 2026**, for straight strings, from the same list of galaxies. I found that work after I had fixed my rules and before I opened my answer.
- The oldest light in the universe already excludes strings heavier than about 1 to 2 in ten million (Gμ/c²) for the usual models of how many strings there are. This search does not beat that. What it adds is a direct look that needs no such model.

What is different here: bent strings are covered too, the limits were fixed on 5 percent of the data before the rest was opened, and chance was measured with 100 scrambled skies.

## How it was done

1. The official list of Euclid's first big release (November 2026) has about 900 million objects. I took all pairs 0.35 to 4 arcseconds apart, both brighter than magnitude 25.5.
2. A pair counts as twins if both members agree in brightness, colour, size, shape and direction. How closely two copies of the same galaxy should agree was measured by doubling 1,106 real galaxies in real Euclid pictures.
3. That left **1,374,845 twins**. Nearly all are ordinary look-alikes that stand side by side by chance.
4. Then the search for lines: four ranges of gap, four lengths, four widths, 64 searches in all.
5. The same was done on 100 skies in which the directions of the gaps had been shuffled. A find had to be so clear that chance would produce it once in 1,000 whole searches.

The limits were frozen on 28 December 2026 at 15:52 (US East). The one real look was at 18:23. The highest score was 12.4 where 23.8 was needed. The best shuffled sky reached 17.4 in the same search.

## What would have been seen

I put artificial strings at random places into the real list and searched again, 60 for every point.

![What the search would have seen](sensitivity.png)

Share of the strings found, for different weights (Gμ/c² times the sine of the tilt, in units of 0.0000001):

| Distance (redshift) | Length | Bend | 1.5 | 1.9 | 2.5 | 3.3 | 4.8 | 7.7 |
|---|---|---|---|---|---|---|---|---|
| 0.3 | 0.5° | 0° | 0 % | 8 % | 10 % | 43 % | 97 % | 100 % |
| 0.3 | 1.5° | 0° | 3 % | 33 % | 83 % | 98 % | 100 % | 100 % |
| 0.3 | 1.5° | 3° | 2 % | 5 % | 43 % | 98 % | 100 % | 100 % |
| 0.3 | 1.5° | 10° | 0 % | 5 % | 8 % | 57 % | 98 % | 100 % |
| 0.3 | 1.5° | 20° | 0 % | 0 % | 0 % | 10 % | 87 % | 100 % |
| 0.3 | 3.0° | 0° | 25 % | 70 % | 90 % | 100 % | 100 % | 100 % |
| 0.8 | 1.5° | 0° | 0 % | 0 % | 0 % | 0 % | 7 % | 68 % |
| 0.8 | 1.5° | 3° | 0 % | 0 % | 0 % | 0 % | 0 % | 47 % |
| 0.8 | 1.5° | 10° | 0 % | 0 % | 0 % | 0 % | 0 % | 13 % |
| 0.8 | 1.5° | 20° | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| 0.8 | 3.0° | 0° | 0 % | 0 % | 0 % | 0 % | 28 % | 100 % |

In plain words: a fairly straight string about 3.5 billion light-years away would have been found nearly always if it weighed 3.3 in ten million or more. That is enormous: 13 kilometres of such a string would weigh as much as the whole Earth. At twice the distance, or strongly bent, it could still hide.

If no string is seen where at least 98 in 100 would be, there are fewer than about 1.6 such pieces per 1,000 square degrees (95 percent sure).

## Weak points

- Close pairs are often counted as one object in the official list. How often was estimated from only 42 pairs, so the numbers for light strings (gap under one arcsecond) are rough.
- Places with very many twins close together were left out, because they are mostly big galaxies that the list has cut to pieces.
- Real strings may have small kinks that my artificial ones do not have.

Programs: [code](code). Data: ESA Euclid DR1 (Euclid Consortium), read from the public archive at IRSA.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
