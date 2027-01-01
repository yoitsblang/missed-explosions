# Left or right: do more galaxies turn one way than the other?

![36 real Webb pictures of spiral galaxies, half of them turning each way](webb_spirals.jpg)

Seen from Earth, a spiral galaxy turns clockwise or anticlockwise. If space has no built-in direction, both must be equally common. In 2025 Lior Shamir of Kansas State University [reported](https://arxiv.org/abs/2502.18781) that in one deep Webb picture 158 of 263 galaxies turn one way and only 105 the other, 60 to 40. If that were true everywhere, it would shake the foundations of cosmology, and some headlines went as far as "our universe may be inside a black hole".

So I counted again, blind, in Webb pictures and in the first pictures of ESA's Euclid telescope.

## The answer

**28,128 clockwise, 28,070 anticlockwise.** That is 50.05 ± 0.21 per cent in Euclid's three deep fields. As even as a fair coin.

![The shares in every field](share.png)

![36 real Euclid pictures of spiral galaxies, half of them turning each way](euclid_spirals.jpg)

- **Euclid, 56,198 spirals:** no preference in any of the three directions, and none among the faint or the bright ones. For galaxies like these a 60 per cent preference is excluded, by the limit I had fixed before.
- **Webb, the very field of the claim:** his directions are right. Where I could read a direction, my blind answer was the same as his in 81 of 84 cases. And his field does lean: I count 47 to 26 there. That is 2.5 errors, too few galaxies to prove anything.
- **Webb, seven other fields:** 263 clockwise, 268 anticlockwise. The lean is not there. This is 2.8 errors below his number. I had fixed 3 as the limit for "excluded", so Webb alone does not reach it.

The simplest reading: one small field leans by chance, and the sky as a whole does not.

## How it was done blind

1. All rules were written down before I looked at a single galaxy: which galaxies count, how the direction is measured, and what would count as a yes or a no.
2. A secret coin decided for every picture whether it was shown as it is or mirrored. The program and the eye saw only those pictures, so nobody could lean towards an answer. The coin was taken off once, at the very end.
3. A program unrolls each spiral and measures which way the arms wind. A mirrored picture has to give the opposite answer. It did for all 78,353 Euclid spirals tested that way.
4. I sorted 300 random Euclid galaxies by eye, without seeing the program's answer. On the half used for the test it was wrong in 2 of 65.
5. With the coin still on, every group had to come out even. It did (largest difference 1.5 errors).
6. A second sample of 30,607 galaxies was chosen without the Euclid team's artificial intelligence, in case that prefers one direction. Result: 49.89 ± 0.29 per cent.

The full record, with every time and every change: **[RULES.md](RULES.md)**. All shares: [Euclid](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/left_or_right/euclid_result.txt), [Webb](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/left_or_right/webb_result.txt). [Programs, my blind answers and the two coins](code/).

## What went wrong on the way

- The first version of the Webb check failed: the program was wrong in 11 per cent of the test galaxies, and my limit was 10. That version was thrown away. Most of the faint Webb galaxies are blobs with no arms to read, so I took brighter and larger ones, looked at all 1,225 of them blind and used the eye, not the program, for the Webb count. 576 had arms I could read. The program gives the same answer for them: 286 to 290.
- That change was made with the coin still on, before any share was known. It is still a change, and it is written in the rules with its time.

## What this does not say

- Euclid sees mostly nearer galaxies than Webb. A preference that exists only in the very early universe is not excluded by Euclid. The Webb part has only 66 readable galaxies that far away (redshift above 1.5): 34 to 32.
- I could read a direction in only 78 of the 200 galaxies of his list that lie on the picture I used.
- "Clockwise" assumes that the arms trail behind the rotation, as they nearly always do.
- An even split is what most earlier studies found too: [Patel and Desmond 2024](https://arxiv.org/abs/2404.06617) and [Stiskalek and Desmond 2024](https://arxiv.org/abs/2410.18884). Shamir disagrees with them and has answered in several papers. New here, as far as I could find, are the count with Euclid and the independent blind recount of the Webb field. I may have missed one.

## Whose pictures and data

- Euclid: ESA/Euclid/Euclid Consortium/NASA, first quick release (Q1), with the shape catalogue and picture package of [Walmsley and others 2025](https://zenodo.org/records/15106473).
- Webb: NASA/ESA/CSA. Pictures and catalogues from the [DAWN JWST Archive](https://dawn-cph.github.io/dja/), made from public Webb programs such as JADES, CEERS and PRIMER.
- The claim and the list of 263 galaxies: [Shamir 2025, MNRAS 538, 76](https://arxiv.org/abs/2502.18781).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
