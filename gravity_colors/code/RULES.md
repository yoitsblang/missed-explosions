# GRAVITY RAINBOW: does gravity bend radio waves and visible light by exactly the same amount?

Written 28 December 2026, 22:57 ET, after I had seen the radio positions, BEFORE I had seen a single Gaia position of these lens images.

## Question
Einstein: gravity bends every colour the same way. Some theories (light coupled to gravity in a special way, some models of quantum gravity, a photon with mass) say: not exactly. Most of the bending in a galaxy lens is done by dark matter, so this is also the question whether dark matter treats all colours alike.
Write: bending(visible) = (1 + k) x bending(radio). Einstein says k = 0.

## Who was first
Egorov, Guzinin, Hakopyan, Troitsky 2013 (arXiv 1306.2716, MNRAS): the idea and the first limits, from one lens (MG J2016+112): radio 1.7 against 5 GHz, and radio against X-rays (k between -0.19 and +0.052, 95 %). They announced a larger sample; I have not found it (to be searched again before anything is public). New here, as far as I know: visible light with Gaia, many lenses.
For the Sun the same is known from other work (radio and visible bending each agree with Einstein). Here it is about galaxies and dark matter.

## Data
- Radio: Radio Fundamental Catalogue rfc_2026d (Petrov and Kovalev 2025), absolute positions of the separate images; and printed VLBI separations from papers where the catalogue has an error above 3 thousandths of an arcsecond (mas).
- Visible: Gaia DR4 positions of the same images (both catalogues use the same frame).
- Sample: ALL gravitational lenses with two or more images that have both. Nothing is picked by its result.

## Measuring
1. D_i = Gaia minus radio for image i, in mas.
2. Pairs (two-image lenses): S = (D_A - D_B) along the line from B to A, divided by the separation. In a lens whose pull is isothermal (true for most galaxies), a shift between the radio core and the visible core of the quasar moves both images equally along this line, so it cancels. S = k. Across the line it does not cancel; this direction (T) is not used for k, but shows how big such core shifts are.
3. Four-image lenses: a lens model (isothermal ellipse + shear) is fitted to the radio positions; then D_i = M_i (k a_i + s), M_i = magnification matrix, a_i = bending angle, s = one unknown core shift for the whole lens. Fit k and s.
4. All lenses together: weighted mean with one extra scatter in mas (fitted, same for all) for what the catalogue errors do not contain.

## Left out, decided now
- Images whose Gaia light is mostly the lens galaxy, or that merge with a neighbour (closer than 0.25 arcseconds).
- Radio images with several parts of equal strength where nobody can say which one is the core.
- Known trap: a lens galaxy close to the faint image pulls the Gaia position inward and looks like k < 0. Lenses where the galaxy has more than a fifth of the light of the faint image within 0.7 arcseconds are listed separately (group 2) and do not count for the main result.

## Verdict, fixed now
- "Einstein is wrong" is not something I may claim. A hint would need 5 sigma, the same sign in at least three lenses, and must survive leaving out any single one. Then: look for the mistake.
- Otherwise the result is the limit on |k| (95 %), given with and without the best lens.
- Test of the method first: made-up skies with k = 0 and k = 0.001 through real lens models.

---
# Result (written 23:20 ET, 28 December 2026)
**Sample.** 48 known lenses were asked in Gaia DR4 and in the radio catalogue (24 of them are in it). Images with both a Gaia and a VLBI position: two or more only in Q0957+561, B1422+231 and B1152+199. (Gaia has no usable second image for B1030+074, J1838-3427, B0218+357, J0134-0931, MG 2016+112; most CLASS lenses are too faint in visible light.)

**Q0957+561, the first lens ever found (6.17 arcseconds):**
- Radio (VLBI, 1980s; Falco, Gorenstein, Shapiro 1991, repeated by Barkana 1999): A - B = (-1252.54, +6046.62) +- 0.04 mas, B1950.
- Gaia DR4 (2017.5), turned into the same coordinates: (-1252.47, +6046.65) +- 0.05 mas.
- Difference along the line: +0.017 +- 0.06 mas. Across: -0.07 +- 0.06 mas.
- Rule 2 (simple): k = (+0.3 +- 1.0) x 10^-5.
- With everything that could disturb it (measured magnification matrix, unknown shift between radio core and visible core up to 0.5 to 2 mas, and the glow of the lens galaxy, which could pull Gaia's image B north by 0.3 +- 0.15 mas, computed from the Hubble pictures of 1995): k between about -1 and +16 x 10^-5. **|k| < 1.6 x 10^-4 (95 %).** The slight plus (about 2 sigma) comes only from my galaxy correction, which Gaia may not need; no hint of anything by the rules.
- Planted effects of 0, 0.0003 and 0.001 come back right (150 made-up skies each).
**Without the best lens:** B1422+231 gives pairs that scatter by 3 to 7 mas, because its images stand only half an arcsecond apart (Gaia measured image A in a special crowded-field mode; Hubble disagrees with it by 3 mas). So only |k| < about 1 x 10^-2. B1152+199: image B sits in the light of its galaxy (group 2 by the rule) and is pulled inward by 24 mas, exactly the trap described above. Not used.
**Compared with before:** radio against X-rays 2013: k between -0.19 and +0.052. This is several hundred times sharper for radio against something that is not radio. (Radio against radio in the same paper is sharper still: 2 x 10^-4 to 2 x 10^-6.)
**Dark matter:** Fadely and others 2010 find that dark matter makes up 50 to 57 % of the mass of this lens inside 2.2 arcseconds, more farther out. So dark matter alone bends both colours equally to about 3 x 10^-4.
**My mistakes on the way:** (1) a wrong Gaia column name cost 15 minutes; (2) I first took the radio separation from Grogin and Narayan 1996 (-1.25271), probably a typing slip there; Barkana 1999 (from Falco 1991) and Bernstein 1997 (length 6.17499, angle -11.7029 degrees) agree on -1.25254. With the slip there seemed to be a 0.27 mas sideways shift. It was not real.
**Literature looked at:** arXiv, Zenodo, Skydex, two web searches: nobody found who compared Gaia with VLBI in lens images for this question.
