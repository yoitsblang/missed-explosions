# Six ring galaxies that are on no ring list I found

Found on the way, while looking through the public colour pictures of the Legacy Surveys (DR11) in the southern sky, where few people have searched for rings. The galaxies themselves have been in automatic catalogues for years. What seems to be unrecorded is their shape.

## The one that looks like an eye

![A golden ball of old stars inside a thin blue ring](J1341-3418.png)

**WISEA J134113.68-341841.4** (RA 205.30676, Dec -34.31156)

We call it **Lang's Eye**. That is a nickname, given on 27 December 2026 by the person who runs this project. It is not an official name: galaxies keep their catalogue numbers.

A round golden ball of old stars, then almost empty space, then a thin blue ring of young stars all the way round. I see no bar and no arms that would connect the two. That is rare. The famous case is Hoag's Object, found by Art Hoag in 1950.

| | |
|---|---|
| Middle | round (axis ratio 0.87 to 0.92), g-r 0.88 |
| Ring | egg-shaped, about 23 x 17 arcseconds (half axes, by eye), g-r 0.1 to 0.2, brightest knots in the north-west |
| Light in g | 26.3 mag per square arcsecond in the ring, 27.5 in the gap: the ring is about three times as bright as the gap |
| Ultraviolet | three faint GALEX sources within 35 arcseconds, two of them on the ring |
| Distance | **redshift 0.102 ± 0.011** (28 December 2026, see below): the light has travelled about 1.3 billion years |
| Size of the ring | about **280,000 light-years** across the long way, anywhere from 230,000 to 350,000 |

**How sure is the ring?** It is very faint. I followed it freely around the galaxy: it stands out against the sky outside it in all 12 directions (6 noise units or more), and against the gap inside it by more than 2.5 noise units in 8 of 12. The same program on 80 random places and 40 other bright objects of the same picture never scored as high (best 0.33, here 0.36). Some very faint light in the gap remains.

![Deep view, and the same unrolled](J1341-3418_deep.png)

*Left: the faint light, dark on white. Right: the same picture unrolled around the centre.*

## How far away it is

![The infrared light of Lang's Eye, and which distance fits](eye_distance.png)

Until 28 December 2026 there were only guesses from colours, and they disagreed: redshift 0.041 (Li 2024), 0.131 (GLADE+) and my own 0.048. NASA's SPHEREx telescope photographs the whole sky in about 100 infrared colours, so it has a rough spectrum of nearly everything. I took the Eye's light from 218 of its public pictures. Old stars all glow in the same pattern, and the farther away a galaxy is, the more that pattern is stretched to the red.

I wrote the rules down first and tested the method on eight galaxies whose distance is known. It had to get six right. It got **seven**; the eighth had only 10 usable pictures because of a bright star beside it. The ring galaxy further down this page (true redshift 0.107) came out at 0.110.

Then the Eye: **0.102 ± 0.011**. The two near estimates, one of them mine, are ruled out. The far one (GLADE+, 0.131) is a little worse but still possible. So the galaxy is about twice as far away as I had said, and **the ring is about twice as big: around 280,000 light-years**. The ring of Hoag's Object, measured the same way, is about 120,000.

**Bigger than all thirty.** In October 2026 [Yang and Li](https://arxiv.org/abs/2610.39629) measured thirty galaxies of Hoag's kind in the same sky survey, all of them north of declination -10. Their largest ring reaches 28 kiloparsecs from the centre (SDSS J215039.21+204249.0), and Hoag's Object reaches 25. The ring of the Eye reaches about **43**, and at least 35 if the distance is at the near end of what is possible. The Eye is not on their list; it lies too far south. Two warnings: they measured the outer edge with a program and I measured by eye, and larger rings of other kinds are known (rings made by a crash between galaxies, or around galaxies with a bar).

This is the distance of the golden middle. Whether the ring lies at the same distance needs a real spectrum of the ring. Numbers: [eye_distance.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/ring_galaxies/eye_distance.csv). Programs: `code/gz.py`, `zf.py`, and `zf_extra.py` for checks made afterwards.

## The big one

![A golden bar inside a blue ring](J1317-2718.png)

**PGC 756954** = WISEA J131728.99-271820.9 (RA 199.37054, Dec -27.30581), z 0.1069 (measured, 6dF)

A golden bar inside a pale blue ring, 19 to 21 arcseconds from the centre. Parts of the ring look like tightly wound arms. At its distance the ring is about **250,000 light-years across**. Barred galaxies with an outer ring are a known kind, so only the size is unusual.

## Two more, found on 28 December 2026

![A pale lens-shaped galaxy with a faint blue ring floating around it](J2315-7116.jpg)

**WISEA J231505.17-711619.9** (RA 348.77156, Dec -71.27222), z 0.0290 (measured, 6dF)

A lens-shaped galaxy of old stars, and around it, loose and very faint, a blue ring. In the normal picture (left) it is all but invisible. The ring runs 17 to 22 arcseconds from the centre, so it is about **73,000 light-years across**. It looks closer to Hoag's Object than anything else on this page except the Eye. The thin streak at the lower right of the core is another small galaxy seen from the edge; I do not know if it belongs to it.

**How sure is the ring?** Less sure than the Eye. The free tracing scores 0.30. None of 80 random places (best 0.27) and none of 23 other bright objects of the same picture (best 0.29) did as well, but it is close. The ring is brighter than the sky outside it in all 12 directions (11 of them by 4 noise units or more), and clearly brighter than the gap inside it in 8 of 12.

![A golden egg inside faint blue rings](J2211-6833.jpg)

**WISEA J221133.94-683301.9** (RA 332.89144, Dec -68.55053)

A golden egg inside faint blue rings that turn into arms. The brightest ring is 11 to 18 arcseconds from the centre, the faint arms reach out to about 22. This one is beyond doubt (score 0.69, best of 109 comparison places 0.46). Nobody had measured its distance. With the same SPHEREx method as for the Eye I get **redshift 0.082 ± 0.011**, so the light has travelled about 1.1 billion years and the bright ring is about **150,000 light-years across**.

Both were in automatic catalogues before. NED has no note and no shape class for either. In the pictures, the right half shows the same place with the faint light brought out.

## The last two, 28 December 2026, afternoon

![A golden centre inside a wide, almost perfectly round ring](J1101-1526.jpg)

**WISEA J110106.91-152655.4** (RA 165.27883, Dec -15.44873), z 0.0806 (measured, from NED)

A golden centre inside a wide, almost perfectly round ring, like Saturn seen from above. The middle of the ring is 10 arcseconds from the centre. At its distance that makes the ring about **100,000 light-years across**, as big as the disc of our Milky Way, and its light has travelled about a billion years.

**What it is not:** it is not a second Hoag's Object. The centre is egg-shaped, and at its two pointed ends it touches the ring. Galaxies of this kind (lens-shaped, with an outer ring) are known. My strict program for free-floating rings therefore turns it down (score 0.22, no better than chance places), although nobody can miss the ring: it is brighter than the sky outside by 8 to 26 noise units in all 12 directions.

![A small golden bar inside a broken blue ring](J2143-4349.jpg)

**WISEA J214329.06-434951.8** (RA 325.87110, Dec -43.83106), distance not measured

A small golden bar inside a loose blue ring, 7 to 10 arcseconds from the centre, with a bright blue knot in the north-east. The ring is not quite closed; parts of it look like arms. The program says 0.46: none of 40 other bright objects of the same picture does as well, and 3 of 80 random places do.

**Found again, not ours:** the same search also stopped at WISEA J213659.54-630351.2, a lovely complete ring. ChrisSnell88 had already posted it in the Legacy Surveys forum on 19 November 2023.

With this the search of the strips I had planned is finished. 1,961 candidates went to the second round; nearly all of them were bright stars or the star fields of the Magellanic Clouds.

## Where I looked

None of the six is in these ring lists (within 60 arcseconds): Chen 2025, Buta 1995, Shamir (DES), Krishnakumar & Kalmbach 2022, Timmis & Shamir 2017, Yang & Li 2026 (Hoag-type galaxies), nor among the places discussed in the Legacy Surveys forum. Added 28 December 2026: they are also not among the 8,052 rings that a program found in the same survey ([Zhang and others 2025](https://arxiv.org/abs/2506.16090)); that list has no galaxies in this part of the sky.

**Not checked yet:** SIMBAD (its server did not answer on 27 December 2026), and the table of the new catalogue of galaxies with polar structures (Bahr 2026, arXiv 2601.02579), which I could not find for download. Nearly nine in ten of its galaxies come from the Siena Galaxy Atlas, and Lang's Eye is not in that atlas. If you know an earlier mention of any of these rings, it belongs here and the credit goes there.

## Simpler explanations (added 30 December 2026)
- **Two things that only line up.** A round galaxy could stand in front of, or behind, an unrelated faint spiral, and together they would look like a golden ball in a blue ring. For the Eye and the golden egg I cannot rule that out: only the distance of the middle is measured. One spectrum of the ring decides it.
- **A gravitational lens (Einstein ring).** Very unlikely for the Eye. A ring 17 to 23 arcseconds wide needs a mass in which stars move at 770 to 890 kilometres per second or more. That is a big cluster of galaxies. Single galaxies reach about 300 to 400, and their rings are a few arcseconds wide at most.

## What would make it more convincing

One spectrum of the middle and one of the ring. That would give the exact distance and show whether the ring belongs to the golden ball and turns around it.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: DESI Legacy Imaging Surveys DR11 (DECam), NED, HyperLeda, VizieR, 6dF Galaxy Survey, GALEX, SDSS DR18 (for the first, wrong distance estimate), NASA SPHEREx (public spectral pictures from IRSA). Sizes with H0 = 70, matter 0.3.
