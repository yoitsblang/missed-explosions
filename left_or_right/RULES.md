# LEFT OR RIGHT: does the universe prefer one turning direction?

Rules written 28 December 2026, 12:32 ET, before any galaxy's direction was measured or looked at. They are not changed afterwards; corrections are added below with a time.

## The question
If space has no built-in hand, spiral galaxies must turn left as often as right, seen from Earth. Lior Shamir (Kansas State University; MNRAS 538, 76, 2025, arXiv 2502.18781) counted 263 galaxies in one small, deep Webb field (JADES, GOODS-South, RA 53.1, Dec -27.8): 158 clockwise, 105 counterclockwise = 60.1 +- 3.0 per cent, by chance about 1 in 1,400. The press made of it that our universe may sit inside a black hole. Patel and Desmond (2024) pooled older surveys and found no preference; Shamir disagrees. I found no test with the Euclid telescope and no independent recount of the Webb field (web search, 28 December 2026; I may have missed one).

Euclid's first public release (Q1, March 2025) covers that very field and about 60 square degrees more in three directions (Fornax, South, North). Data: the Euclid team's own shape catalogue and picture package (Walmsley and others 2025, Zenodo 15106473), about 380,000 galaxies.

## The sample
**S1:** share of votes above 0.5 for each of: "features or disk", "not edge-on", "has spiral arms" (Zoobot, the Euclid team's program). **S2 (control for a hand hidden in Zoobot):** no Zoobot at all; every galaxy above a size and brightness limit, clear spirals chosen only by the strength of our own score, which cannot know left from right.

## The measurement
1. **Blind coin.** Every picture is mirrored or not by a coin flip fixed by a secret seed. The program and the eye see only the coin-flipped pictures. The coin is taken off once, at the end.
2. **The program** straightens the galaxy's tilt, unrolls it around the centre (logarithm of the distance against the angle) and compares the strength of left-winding and right-winding waves (1 to 6 arms), pitch 8 to 50 degrees. Score H = (L - R)/(L + R). A mirrored picture must give -H; this is checked on every galaxy (difference below 0.02, else the galaxy is dropped).
3. **How often it is wrong** (e): 300 random galaxies of S1 are sorted by eye from coin-flipped pictures, without seeing the program's answer. The limit on |H| is set on 150 of them, the error is measured on the other 150. The program is used only if e is below 10 per cent. No further tuning.
4. The true share is p = (q - e)/(1 - 2e), q being the counted share.
5. **Which way is up:** the pictures are compared with an independent sky survey to learn whether the package shows the sky or its mirror image.

## The questions and the limits (fixed now)
- **Q1 (main):** Euclid Deep Field Fornax, the 12 square degrees around Shamir's field. Preference confirmed if q differs from 0.5 by 3 errors or more. Shamir's 60 per cent excluded for these galaxies if p is 3 or more errors (both errors joined, his 3.0 per cent included) below 0.601 on his side and also not above it on the other side.
- **Q2:** the same for the fields South and North, and all three together. Limit 3.5 errors, because these are more looks.
- **Q3:** Shamir says that the effect grows with distance. Four groups of equal size by brightness (and by distance, if the package has it); the faintest and the farthest group are reported in any case. Limit 3.5 errors.
- **Control:** before the coin is taken off, the shares must agree with 0.5 within 3 errors in every field; otherwise the coin or the program is broken and nothing is reported.

Simulated power: 1,000 galaxies see a true 60 per cent with 98 to 100 per cent chance even with 10 per cent of mistakes; 3,000 see 55 per cent with 91 to 99 per cent; 10,000 see 52 per cent with 57 to 78 per cent.

## What this cannot say
Shamir's Webb galaxies are mostly farther and fainter than what Euclid shows clearly. A null result here excludes a preference shared by all galaxies in that direction, not one that exists only far away. For that there is **part 2, the same program, unchanged, on Webb pictures**: his own 263 galaxies (positions printed in his paper) and the Webb fields GOODS-North, CEERS, UDS and COSMOS.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

---
**Added 12:34 ET, before any picture was looked at or measured (details, no limits changed).**

*Numbers.* The Euclid package lists 380,111 galaxies; 78,353 pass S1. The program gets 98 to 99 per cent of 900 made-up spirals right, and a mirrored picture gives exactly the opposite score. Pictures that are not square are measured as they are.

*S2 (no Zoobot):* the 195,716 galaxies that pass the team's own size and brightness cut; clear spirals = the same limit on |H| plus a limit on the strength of the winding waves, both set on the 150 training galaxies.

*Part 2, Webb:* public F200W mosaics and catalogues of the DAWN JWST Archive (grizli v7): GOODS-South (gds v7.2, Shamir's field), GOODS-North (gdn v7.4), CEERS (v7.4), PRIMER-COSMOS east and west (v7.4), PRIMER-UDS north and south (v7.2), NEP-TDF (v7.5). Galaxies: F200W (or F277W) brighter than magnitude 25.0, half of the light outside 0.20 arcsec, not a star. Pictures: arcsinh, 8 bit, coin-flipped with a second secret seed. The limits on |H| and strength are set on 150 pictures from all fields sorted by eye, the error e is measured on 150 others; used only if e is below 10 per cent.
- **P1:** his 263 galaxies: how many the program and the blind eye can sort, and how often they agree with his printed direction. His extra 82 unclear ones (Tables 3 and 4) are done too.
- **P2:** his field with our own selection: share, against 0.5 (3 errors) and against 0.601.
- **P3:** each other direction and all of them together: share, against 0.5 (3.5 errors) and against a preference of the size he found, on either side.
- **P4:** near against far: two halves by distance (the archive's photometric redshift), 3.5 errors.

An older worry is written down here too: his 105 and 158 are what is left after his program's own cut; if two overlapping lists of the same field give different shares, that is a finding about the counting, not about the universe.

**Added 12:49 ET, still before any Euclid picture was seen and before any coin was taken off.**
- *Setting the limits:* |H| limit = the lowest of 0.1, 0.2, 0.3, 0.4, 0.5, 0.6 at which no more than 3 in 100 of the readable setting galaxies are sorted against the eye. Strength limit for S2 = the middle value of the readable setting galaxies.
- *Webb eye sample:* 300 random galaxies of all eight fields among those with |H| above 0.2 and strength above 0.5 (most of the rest are smooth blobs with nothing to sort).
- *Which way round:* the Euclid pictures are the sky as seen, not mirrored: 22 of 26 bright galaxies fit the Legacy Surveys best without any turn or mirror, the other 4 are ties. H above 0 = the arms open anticlockwise going outward = the galaxy turns clockwise if its arms trail.
- *Second check of the program, not planned:* 95 Galaxy Zoo 1 galaxies with more than 80 per cent of the human votes for one direction (of 400 asked, the picture server gave 95): agreement 91 per cent at |H| above 0.3, 98 above 0.4, 100 above 0.5.
- *P1, blind eye finished (coin on):* of the 345 printed positions 269 lie on the F200W mosaic (200 of his 263 sorted ones, 69 of the 82 unclear ones). The eye can read a direction in 78 of the 200 and in 6 of the 69. At |H| above 0.3 program and eye agree in 44 of 45.

**Change to the Webb part, 12:52 ET, coin still on, no share known.** I looked at the first 60 random pictures of the planned Webb eye sample: only about 6 show arms that can be read; the rest are faint blobs. Blobs have no direction, so they would hide a real preference. New selection, taken from his own galaxies: F200W brighter than 23.0, half-light radius above 0.30 arcsec, signal above 12 (nine in ten of his readable galaxies are inside). A new random eye sample of 300 is drawn from these with |H| above 0.2. The first 60 are not used.
**Watering down.** If only a part f of the counted galaxies has readable arms, a true preference p shows as q = 0.5 + f (1 - 2e)(p - 0.5). f and e both come from the 150 testing galaxies, for Euclid and for Webb. The comparison with his 60.1 per cent is made for readable galaxies, with this formula and the errors of f and e included.

**Result of the Webb check, written 12:57 ET, coin still on, no share known: NOT PASSED.** By the rule above the limit on |H| came out as 0.2 (1 of 53 readable setting galaxies wrong). On the 150 testing galaxies 44 were readable and the program disagreed with the eye on 5 of them = 11.4 per cent. The limit was 10 per cent. So the program alone may not be used for the Webb part at 0.2, and it is not used.

**Second version for the Webb part, written 12:57 ET, before any new picture was looked at.** The 300 galaxies above are used up and do not count for the check any more.
- Sample: same brightness, size and signal limits as in the 12:52 change, but |H| above 0.4: 1,347 galaxies in the eight fields.
- **The eye decides, not the program.** Every one of the 1,347 is looked at once, coin-flipped, in random order across all fields, without its name, field, distance or program answer. Answer: left, right, or not readable. Only readable ones are counted. A habit of my eye (seeing one hand more often) is taken out by the coin.
- Check: on the galaxies not seen before, eye and program must disagree in fewer than 10 per cent; if not, nothing is reported for Webb except his own galaxies (P1).
- Counted share against 0.5 (his field 3 errors; the other seven fields and all together 3.5 errors), against his 0.601, and near against far (3.5 errors), as planned in P2 to P4. The disagreement rate counts as the error of the eye, e.
- Before the coin is taken off, coin-on shares must agree with 0.5 within 3 errors.
*Detail, 12:58 ET, before the first new picture was opened:* his own list (P1) is left out here and galaxies that lie in two overlapping mosaics count once; that leaves 1,225 galaxies, 123 of them were in the first check.


**Result of the second Webb check, 13:08 ET, coin still on: PASSED.** All 1,225 galaxies were looked at once (fingerprint of the answers 2c5bc2eec952fbb73efdc3fc). 576 can be read by eye. Among those not seen before, eye and program disagree on 20 of 515 = 3.9 per cent (limit 10). Coin-on control: 55.2 +- 2.1 per cent "left" in all, 2.5 errors, inside the 3-error limit; every field is within 3 errors too. My eye may lean a little towards one hand; the coin takes that out.

**Before the Webb coin is taken off, 13:13 ET (fingerprint of the finished evaluation program: 15be50999209d970ea32014b; tested with made-up coins only):**
- *P2 in two forms:* (a) our galaxies of his field without his list, (b) the same plus those of his list that pass the same brightness, size, signal and |H| limits and can be read by eye.
- *P3b, his two-pole idea:* Shamir links the preference to the Milky Way: more galaxies turn against our own galaxy's direction. Then the sign must flip between the southern galactic sky (his field, UDS) and the northern (GOODS-North, CEERS, COSMOS, NEP), and adding all fields plainly would hide it. So all fields are also added with the northern sign turned round, with and without his field; limit 3.5 errors. The same is done for Euclid (Fornax and South against North).
- *e* = 0.039 +- 0.009, used as it stands. The comparison with his 60.1 per cent includes his own error of 3.0.

**Webb result, coin taken off once, 13:13 ET.** Nothing was changed afterwards.
- *P1, his own galaxies:* where my blind eye could read a direction, it is his direction in 75 of 78 of his sorted galaxies and in 6 of 6 of his unclear ones. So "clockwise" means the same for both of us and his list is not wrong. But I can read only 78 of the 200 that lie on our mosaic.
- *P2, his field:* (a) without his list 27 clockwise, 18 anticlockwise = 60.0 +- 7.3 per cent; (b) with those of his list that fit 47 to 26 = 64.4 +- 5.6 per cent, 2.5 errors from an even split. Under the limit of 3. The lean in this small field is real as a count, and too small a number to prove anything.
- *P3, seven other fields:* 263 clockwise, 268 anticlockwise = 49.5 +- 2.2 per cent. Corrected for my mistakes 49.5 +- 2.4, which is 2.8 errors below his 60.1 +- 3.0. No single field passes 3.5 errors (the largest is UDS north, 30 to 46, 1.8 errors, towards the other side). All eight fields: 310 to 294 = 51.3 +- 2.0.
- *P3b, his two-pole idea:* 50.7 +- 2.0 with his field, 48.8 +- 2.2 without.
- *P4:* near half 47.9 +- 2.9, far half 52.8 +- 2.9, difference 5.3 +- 4.5 points; beyond redshift 1.5 34 to 32.
- **Reading:** no preference shared by the Webb sky at the size he found. The limit that I set for "excluded" (3 errors) is not reached by Webb alone: 2.8. The Euclid part decides more.

**Euclid check, 13:22 ET, coin still on, no share known: PASSED.** The 300 random S1 galaxies were sorted by eye, blind (fingerprint of the answers e5a69647ed5cab3d805cb5be); 136 can be read. By the rule the limit is |H| above 0.2 (1 of 49 readable setting galaxies wrong). On the 150 testing galaxies the program disagrees with the eye on 2 of 65 = 3.1 +- 2.1 per cent = e (limit 10). Readable share of the kept testing galaxies f = 0.591 +- 0.047 (65 of 110). Strength limit for S2: 0.666.
*The evaluation program is finished before the coin comes off* (fingerprint da1cb9b9b5b5c2a18fecaecd, tried with a made-up coin only). It counts Q1 to Q3 and the two-pole idea for S1 and S2, and also the stricter limits 0.5, 0.6 and 0.7. For S2 the correction with f is only a guide, because f was measured on S1.

**Euclid result, coin taken off once, 13:56 ET.** Nothing was changed afterwards. The control run just before, with the coin on, gave an even split everywhere (largest deviation 1.5 errors). 219,572 galaxies measured, the mirror check dropped none.
- *Q1, all three fields:* 28,128 clockwise, 28,070 anticlockwise = **50.05 +- 0.21 per cent**. Corrected for galaxies in which nothing can be read and for mistakes: 50.09 +- 0.38. His 60.1 +- 3.0 is 3.3 errors above that: excluded by the limit of 3 set before. The error left over is almost only his own.
- *Q2, each field:* Fornax 49.67 +- 0.49, South 49.98 +- 0.31, North 50.34 +- 0.36. No field passes its limit (largest 0.9 errors).
- *Q3, faint against bright:* four groups 49.91, 49.94, 50.25, 50.11 (each +- 0.42). No trend.
- *Two-pole idea* (north turned round): 49.82 +- 0.21, 0.9 errors.
- *Second sample S2* (30,607 galaxies, 52 per cent also in S1): 49.89 +- 0.29. Two-pole idea 49.37 +- 0.29, 2.2 errors, the largest number of all 26 lines; one that large is expected among so many.
- *Stricter limits:* 50.05 +- 0.31, 50.09 +- 0.39, 49.55 +- 0.54.
- **Reading:** galaxies in these three directions turn left as often as right, to within about 0.8 percentage points (95 per cent). The preference reported from Webb pictures is not in the Euclid sky. Euclid sees mostly nearer galaxies than Webb, so a preference that exists only in the very early universe is tested by the Webb part alone (z above 1.5: 34 to 32).
