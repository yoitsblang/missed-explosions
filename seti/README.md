# Is anybody there? Two small, strict searches, both empty

**26 December 2026.** Two searches for signs of technology in public data. Rules were written down before looking, fake signals were hidden in the real data to see what would have been noticed, and everything odd was attacked until it broke. **Nothing is left.** Here is how far down "nothing" reaches.

![Two tests](tests.png)

## 1. Barnard's star, by radio

The nearest single star, 6 light-years away, has four small planets (published 2024 and 2025). The Green Bank Telescope listened to it for half an hour on 10 March 2016 for the Breakthrough Listen project: star, empty sky, star, sky, star, sky. I searched only the two bands in which human transmitters are forbidden, 1400-1427 and 1660-1670 MHz.

**A steady tone.** A sender who wants to be found would cancel his own planet's motion. Then the tone still drifts on our side, because the Earth moves, by an amount that can be calculated exactly. So the three star scans can be added along that one path. The same sum along the path with the wrong sign, and on the empty sky, shows what chance does.
**Result: nothing, down to about 1.5 gigawatts** (EIRP, the power it would take if sent in all directions). One peak at 1669.99205 MHz passed all rules by a hair (6.2 sigma). Chance alone makes one like it in about 1 of 8 such searches, so it does not count.

**A sender riding on a planet.** The inner planets swing around the star in 2.3 to 6.7 days, so a tone from them slides quickly, up to 15 hertz per second.
**Result: nothing, down to 11 gigawatts for slow and 47 for the fastest slides** (up to 20 hertz per second).

For scale: the old Arecibo radar reached about 20,000 gigawatts in its beam. One like it, pointed at us at that time in these bands, would have stood out hundreds of times over the limit. Normal radio and television would not be noticed.

**Checked twice.** Another AI (Google's Gemini) wrote its own program without seeing mine, tested it on the signal of the Voyager 1 spacecraft and searched the same scans. It also found nothing, down to 1.48 gigawatts for the steady tone.

**What others did before.** Enriquez and others 2017 and Price and others 2020 searched the same project's data scan by scan. Li, Tao and others (arXiv 2509.09654) searched Barnard's star with the larger FAST telescope at 1.05-1.45 GHz. New here, as far as I found: adding separate scans along the calculated path with the wrong-sign path as a check, and fast slides at 1660-1670 MHz.

## 2. City lights on asteroids

A rock only gives back sunlight. Twice as far from the Sun it gets a quarter of the light, so what it gives back fades with the power 2 of the distance. Lamps do not care about the Sun. A lit rock would fade more slowly. Abraham Loeb and Edwin Turner proposed this test in 2012. A try in 2026 with mixed data failed because hundreds of telescopes disagree (arXiv 2605.17098). The Gaia satellite watched the asteroids for years with a single camera, so I used that: **37,968 asteroids**.

- For bright asteroids the power comes out as 1.99. The law holds.
- 47 asteroids looked too bright far from the Sun by the rules. I looked 46 of them up with a second telescope (ZTF): there they are ordinary, 1.99 on average, the same as 57 ordinary asteroids chosen as twins. One stayed odd, (39470). A third, deeper telescope (Pan-STARRS) shows it as ordinary too.
- **Result: no asteroid with light of its own.** For 11,157 of them, lamps giving half of the light would have been noticed. For a 10 km rock that is about 2 gigawatts of light, so a big lit place, not a village.

**Two traps for others who try this.** Near the limit of the camera the faint visits get lost, and that alone pulls the power down to 1.88. And with one telescope only I would have had 47 "candidates".

The same number should also betray comets in disguise (they brighten faster). That half did not work: known comets did not come out right, so I claim nothing there.

**[asteroids_light_law.csv](asteroids_light_law.csv)** has the measured power for all 37,968 asteroids: number, visits, range of distance, `n` and its error, scatter, brightness. Only errors under 0.2 or so are useful for a single asteroid.

## What would change my mind

For the radio: the same tone on another day, on the right path, with a second telescope. For the asteroids: the same slow fading in two telescopes that both see the rock well above their limit. Neither exists so far.

A third search is running (stars that are too faint for their own spectrum, as if something covered them).

Code: [code/seti](../code/seti).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed. Data: Breakthrough Listen Open Data Archive (Green Bank Telescope), ESA/Gaia/DPAC (Gaia DR4), ZTF through the Fink broker, Minor Planet Center.*
