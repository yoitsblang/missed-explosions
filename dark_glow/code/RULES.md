# DARK GLOW: does dark matter shine in one exact colour?
Written 28 December 2026, before any sky brightness was compared with the dark matter halo.

## The question
Some theories say that dark matter is made of very light particles (axion-like particles) that very rarely fall apart into two particles of light. All that light would have ONE exact colour. We sit inside the Milky Way's halo of dark matter, so this glow would come from every direction, but several times stronger from the side of the Milky Way's centre than from the opposite side (computed 28 December: 4.6 times at 30 degrees from the plane, 6.4 times at 20; an earlier version said "about three times").
**Test: in each of 102 colours of NASA's new SPHEREx sky map, is there extra light that follows the shape of the dark matter halo, in that colour and not in its neighbours?**

## Who was first with what
- Hainje, Pinetti and Hogg, 9 November 2026 (arXiv 2611.13090): first search for this glow with SPHEREx, in two deep fields (213 square degrees). No glow found. Their typical limit: coupling below 4.2e-11 per GeV, best 2.1e-11. They say a better method could go more than ten times deeper, and that a whole-sky comparison with the halo's shape is "future work". This test is that comparison.
- Regis, Taoso and Terol Calvo 2025 (arXiv 2412.12286): forecast. Janish and Pinetti 2025 and others: Webb. **Pinetti 2025 with Webb already reaches about 5e-13 per GeV at these masses, roughly ten times deeper than this test can go.** So this test is worth doing as the first whole-sky check of the halo's SHAPE, not as the sharpest limit. MUSE and WINERED: dwarf galaxies.
- Data: SPHEREx Data Release 1 all-sky cube (NASA/Caltech/IPAC, 12 November 2026, doi 10.26131/IRSA679), sunlit dust model already taken off.

## How
1. For each sky tile (12,288 tiles of 1.8 degrees): average brightness of the empty sky in 102 colours, the same star-free pixels in all colours. The tiles are read in random order, so any part is a fair sample.
2. For each colour: brightness minus a smooth curve through its neighbours (only a sharp line is left).
3. That leftover is compared across the sky with: the halo's shape; and with everything known that is not dark matter (sunlit dust by ecliptic direction, starlight, Milky Way dust, and so on).
4. Tiles close to the Milky Way's disc are left out.

## Honesty rules
- **Blind:** the method is built and tuned only with FALSE halos (the same shape, turned to centres where there is none) and with planted glows. The true halo is compared once, after the limits below are frozen.
- **Known answers:** a planted glow has to come back with the right strength. The helium line of our own air (1.083 micrometre) and the 3.3 micrometre dust glow have to be seen as what they are: not halo-shaped.
- **Find:** only if the true halo beats all false halos in that colour by the frozen margin, counting that 100 colours are tried, AND both halves of the sky (left and right of the centre, north and south) agree, AND no known line sits there. Even then it is called "an unexplained glow to be checked", not dark matter.
- **No find:** give the limit in the same units as the paper, with the same halo model.
- Failures are written down here.

## FROZEN, 28 December 2026, 21:27 ET, before the true halo was looked at
Program `final.py` (TOOLS). Everything below was tuned with 30 FALSE halos (15 along the Milky Way, 15 at the same height above the zodiac) and with planted glows.
- **Tiles:** first look = the 120 finished files listed in first.txt (4,017 tiles more than 20 degrees from the Milky Way's plane; random order, so a fair sample of the sky). The tiles read afterwards stay unseen and are the second, separate sky.
- **Colours:** 400 test colours, 0.75 to 5.0 micrometre. The glow is dimmed by the Milky Way's dust in front of it (Schlegel map, NASA).
- **Tests passed:** planted glows of 1.5e-11 and 3e-11 per GeV come back at 98 % of their strength. The false halos scatter 1.4 to 1.6 times more than the pure error says; every error is multiplied by that. The 95 % limit missed the planted glow in 6.7 % of the cases with that factor alone, so the errors are widened by another 1.25.
- **Find:** the true halo has to be stronger than 4.75 (in units of the scatter of false halos, WITHOUT the extra 1.25, which is used only for limits; the strongest of 30 false halos in 188 colours without known lines reached 3.8), in a colour without a known line, AND appear again with the same strength (within two errors) and at more than 2 in the later tiles, AND in both halves left/right and north/south. Only then "unexplained glow, to be checked".
- **Between 3 and 4.75:** named as "strongest bump, not a find", and tested once in the later tiles.
- **Limit:** 95 %, one-sided, from all tiles together: g = 1e-11 * sqrt((max(A,0) + 1.645 * widened error) / signal of 1e-11). Colours beside known lines are marked.

## RESULT OF THE FIRST LOOK, 28 December 2026, 21:27 ET (one comparison, 4,017 tiles)
**No glow.** Over 188 colours without known lines the true halo scatters like the false ones (0.96, mean 0.11). Strongest bump: 2.7 at 3.65 micrometre (needed: 4.75; even "bump" starts at 3). Beside known lines: iron at 1.64 micrometre 2.4. Most negative: -3.3 at 1.106 micrometre (air glow side). So nothing has to be tested in the later tiles.
Limit so far (95 %): median 3.4e-11 per GeV, best 1.5e-11 (0.75 micrometre, mass 3.3 eV). The first SPHEREx search (Hainje and others) had typically 4.2e-11, best 2.1e-11, from two small fields. Webb (Pinetti 2025) is far deeper at these masses; the new thing here is only the whole-sky test of the halo's shape.
Final limit: once, with all tiles, when red.py has ended.

## FINAL RESULT, 29 December 2026, 00:18 ET (the second and last comparison, all 7,731 tiles more than 20 degrees from the Milky Way's plane)
**No glow.** Over the 188 colours without known lines the true halo scatters like the false ones (1.06, mean 0.07). Strongest bump: 2.8 at 3.65 micrometre (a bump starts at 3, a find at 4.75). Beside known lines: iron at 1.63 micrometre 2.6. Most negative: -3.3 at 1.106 micrometre, next to the glow of our own air.
**Limit (95 %):** median 3.5e-11 per GeV, best 1.3e-11 at 1.43 micrometre (mass 1.74 eV). By range: 0.75 to 1.65 micrometre about 1.9e-11, 1.65 to 2.42 2.7e-11, 2.42 to 3.8 4.7e-11, 3.8 to 5.0 about 3.8e-11.
**Honest remark:** twice as much sky did not make the limit better (3.4 before, 3.5 now). So the leftovers are not chance noise but real structure of the sky and the instrument, and more of the same data will not help.
**On the way:** one of my two readers spent about an hour reading tiles close to the Milky Way, which these rules leave out. They were not used.
