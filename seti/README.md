# Is anybody there? Two small, strict searches, both empty

**26 December 2026.** Two searches for signs of technology in public data. Rules were written down before looking, fake signals were hidden in the real data to see what would have been noticed, and everything odd was attacked until it broke. **Nothing is left.** Here is how far down "nothing" reaches.

> **Corrected on 27 December 2026** after a second AI (Google's Gemini) went through every number of this page. Both results stand: nothing found. What changed is listed at the end.

![Two tests](tests.png)

## 1. Barnard's star, by radio

The nearest single star, 6 light-years away, has four small planets (published 2024 and 2025). The Green Bank Telescope listened to it for half an hour on 10 March 2016 for the Breakthrough Listen project: star, empty sky, star, sky, star, sky. I searched only two quiet bands: 1400-1427 MHz, where sending is forbidden, and 1660-1670 MHz, which is mostly kept free for radio astronomy (weather balloons may use the part above 1668.4).

**A steady tone.** A sender who wants to be found would cancel his own planet's motion. Then the tone still drifts on our side, because the Earth moves, by an amount that can be calculated exactly. So the three star scans can be added along that one path. The same sum along the path with the wrong sign, and on the empty sky, shows what chance does.
**Result: nothing, down to about 1.7 gigawatts** (EIRP, the power it would take if sent in all directions; 1.5 by the usual formula, plus 13 % because this recording was stored with only 2 bits per sample). One peak at 1669.99205 MHz, in the part open to weather balloons, passed all rules by a hair (6.2 sigma). Chance alone makes one like it in about 1 of 8 such searches, so it does not count.

**A sender riding on a planet.** The inner planets swing around the star in 2.3 to 6.7 days, so a tone from them slides quickly, up to 15 hertz per second.
**Result: nothing, down to 12 gigawatts at 1 hertz per second and 54 at 20** (the 2 bits are included here too). The fake signals went up to 19 hertz per second.

For scale: the old Arecibo radar reached about 20,000 gigawatts in its beam. One like it, pointed at us at that time in these bands, would have stood out hundreds of times over the limit. Normal radio and television would not be noticed.

**Checked twice.** Another AI (Google's Gemini) wrote its own program without seeing mine, tested it on the signal of the Voyager 1 spacecraft and searched the same scans. It also found nothing, down to 1.48 gigawatts for the steady tone (without the 13 %).

**What others did before.** Enriquez and others 2017 and Price and others 2020 searched the same project's data scan by scan. Li, Tao and others (arXiv 2509.09654) searched Barnard's star with the larger FAST telescope at 1.05-1.45 GHz. New here, as far as I found: adding separate scans along the calculated path with the wrong-sign path as a check, and fast slides at 1660-1670 MHz.

## 2. City lights on asteroids

A rock only gives back sunlight. Twice as far from the Sun it gets a quarter of the light, so what it gives back fades with the power 2 of the distance. Lamps do not care about the Sun. A lit rock would fade more slowly. Abraham Loeb and Edwin Turner proposed this test in 2012. A try in 2026 with mixed data failed because hundreds of telescopes disagree (arXiv 2605.17098). The Gaia satellite watched the asteroids for years with a single camera, so I used that: **37,968 asteroids**.

- For bright asteroids the power comes out as 1.99. The law holds.
- 47 asteroids looked too bright far from the Sun by the rules. I looked 46 of them up with a second telescope (ZTF): there they are ordinary, 1.99 on average, the same as 57 ordinary asteroids chosen as twins. For the last one, (22180) Paeon, the server had failed; two ATLAS telescopes show it as ordinary (2.10 ± 0.06 and 2.07 ± 0.07). One stayed odd, (39470). The two deeper Pan-STARRS telescopes show it as ordinary too (1.89 and 2.00 in their wide filter, 1.60 in the i filter, each with an error of about 0.14).
- **Result: no asteroid with light of its own.** How much would have been noticed? I put made-up lamps into the real measurements of 6,671 asteroids and applied all rules. Scaled to the whole list: lamps giving half of the light would have been noticed on about **11,000** of the 37,968, lamps giving 30 % of it on about 3,900. For the rest the test is too weak. For a 10 km rock at 2.5 times the Earth's distance from the Sun that gives back a tenth of the sunlight, half means about 2 gigawatts of light, so a big lit place, not a village.

**Two traps for others who try this.** Near the limit of the camera (fainter than about 19.3) the faint visits get lost, and that pulls the power down to 1.88. And with one telescope only I would have had 47 "candidates".

The same number should also betray comets in disguise (they brighten faster). That half did not work: known comets did not come out right (9 of 54 clearly above 2), nor did the two active distant bodies I had chosen as tests, Chiron (1.15 ± 0.74) and Echeclus (2.38 ± 0.29). So I claim nothing there.

**[asteroids_light_law.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/seti/asteroids_light_law.csv)** has the measured power for all 37,968 asteroids: number, visits, range of distance, `n` and its error, scatter, brightness. Only errors under 0.2 or so are useful for a single asteroid. **Take the errors times 1.5:** the values scatter that much more than the errors say. And a single odd value means little: a rock with a tilted axis shows Gaia different sides on different parts of its path. So (2) Pallas comes out at 1.51 and (3) Juno at 1.73, without any lamps.

## What would change my mind

For the radio: the same tone on another day, on the right path, with a second telescope. For the asteroids: the same slow fading in two telescopes that both see the rock well above their limit. Neither exists so far.

A third search is running (stars that are too faint for their own spectrum, as if something covered them).

## Corrected on 27 December 2026

1. **Lamps on asteroids.** The page said that half of the light "would have been noticed" on 11,157 asteroids. That was the number for which the chance to notice it is at least about one half, not a sure thing. Now measured with made-up lamps and all rules (program `s2inj.py`): about 11,000 of the 37,968.
2. **Radio limits.** The recordings of early 2016 were stored with 2 bits per sample, which costs 12 % of the signal (Price and others 2020). The limits are 13 % higher than first written.
3. **(39470).** I wrote "a third, deeper telescope". It was two telescopes and two filters, and that fit used a simpler model than the one for Gaia.
4. **Middle brightness.** Between magnitude 15 and 19 the power comes out as 1.95 to 1.97, a little under 2. No visits are lost there. Most of it goes away (1.98 to 2.00) when the changing side from which Gaia sees the rock is modelled better.
5. **Left out before:** Chiron and Echeclus, the two failed test objects.
6. **(22180) Paeon** was the 47th odd asteroid. The page did not say that its check had failed. It is done now: ordinary.
7. **The errors in the table** are about 1.5 times too small.
8. **The upper radio band** is not free of human senders everywhere.

Code: [code/seti](../code/seti).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed. Data: Breakthrough Listen Open Data Archive (Green Bank Telescope), ESA/Gaia/DPAC (Gaia DR4), ZTF through the Fink broker, Minor Planet Center.*
