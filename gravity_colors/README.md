# Does gravity bend every colour by the same amount?

Einstein says yes. A radio wave and a ray of blue light that pass the same galaxy must be bent by exactly the same angle. Some newer ideas say: maybe not quite. If light had a hidden extra link to gravity, or if dark matter treated colours differently, radio and visible light would take slightly different roads.

**Result: at the first gravitational lens ever found, radio waves and visible light are bent by the same amount to within about 1.6 parts in 10,000 (95 % sure). Before all possible disturbances are counted, the two measurements even agree to 1 part in 100,000. More than half of the bending there is done by dark matter. So dark matter does not play favourites with colours either.**

![Hubble picture of Q0957+561 and the comparison](two_rulers.jpg)

*Left: Q0957+561, seen by Hubble. The two blue-white lights are the same quasar, whose light has travelled about 9 billion years. The galaxy between them bends its light around both sides. Right: where Gaia finds image A in visible light, compared with radio. If gravity bent visible light only 0.1 % more, the point would sit at the ring above.*

## How it works

The farther light is bent, the farther apart the two images stand. So the distance between them is a ruler for the bending. I compared two rulers:

| | Distance between the images | Measured |
|---|---|---|
| Radio waves (13 centimetres long) | 6.17499 arcseconds, ± 0.00004 | 1980s, many radio dishes joined into one (Gorenstein, Falco, Shapiro and others) |
| Visible light (0.0006 millimetres) | 6.17501 arcseconds, ± 0.00005 | 2014 to 2020, ESA's Gaia satellite, data release 4 of December 2026 |

The waves differ in length by a factor of about 200,000, and more than 30 years lie between the measurements. The difference is 0.00002 arcseconds, less than the error. Think of measuring the road from New York to Los Angeles twice and being off by some ten metres.

## What could fool me, and what is left

- **The radio light and the visible light may come from slightly different spots of the quasar.** The lens enlarges such a shift differently in both images. I let this shift be free, using the enlargement measured from the radio jets (Barkana and others 1999).
- **The glow of the galaxy.** It lies under image B and could pull Gaia's position by up to about 0.0003 arcseconds. I worked this out from Hubble pictures. This is the biggest uncertainty, much bigger than Gaia's own error.
- With all of this, the difference in bending lies between about -1 and +16 parts in 100,000. The small plus comes from my correction for the galaxy's glow, not from the measurement itself. It is no sign of new physics.
- I tested the method with made-up skies. A built-in difference of 3 parts in 10,000 is found again correctly, and no difference gives none.

## The honest weak spot: it is one lens

I wanted many lenses. I asked Gaia about 48 known ones. Only 24 of them are in the catalogue of the big radio networks, and only three have two images that both sides measured. In B1422+231 the images stand so close together that Gaia is off by several thousandths of an arcsecond. In B1152+199 the faint image drowns in the light of its galaxy. Without Q0957+561 the limit is only about 1 %.

## Who did what

- The idea and the first limit: **Egorov, Guzinin, Hakopyan and Troitsky 2013** ([paper](https://arxiv.org/abs/1306.2716)). They used the lens MG J2016+112. Radio against radio, their limit is sharper than mine. Radio against something very different (X-rays) allowed differences between -19 % and +5 %. The comparison of radio with visible light at this sharpness is, as far as I could find, new. If you know an earlier one, please tell me and I will add it.
- The Sun has been used for the same question for a long time. Cassini's radio signals and other measurements agree with Einstein to about 2 parts in 100,000 there. But the Sun has no dark matter to speak of.
- Dark matter share of this lens, 50 to 57 % inside 2.2 arcseconds and more farther out: Fadely and others 2010 ([paper](https://arxiv.org/abs/0909.1807)).
- Radio positions: Falco, Gorenstein and Shapiro 1991, as given by Barkana and others 1999 ([paper](https://arxiv.org/abs/astro-ph/9808096)) and Chae 1999 ([paper](https://arxiv.org/abs/astro-ph/9906179)). One other paper prints 1.25271 instead of 1.25254 arcseconds for one part of the distance. That is probably a typing slip, and I nearly fell for it.
- Radio Fundamental Catalogue: Petrov and Kovalev 2025. Gaia: ESA/Gaia/DPAC. Pictures: NASA/ESA Hubble Space Telescope (programmes 10569 and 5979), Hubble Legacy Archive.
- The discovery of the lens: Walsh, Carswell and Weymann 1979.

Rules (written before I looked at Gaia's positions), results and all programs: [code](code/RULES.md).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
