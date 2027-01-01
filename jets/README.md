# Looking down the barrel

**48 black holes that fire a jet straight at us. Nobody I could find had given their distance. The light of two public telescopes shows how far away they are, or how far away at least.**

![31 jets around us, with real photos, sorted by the travel time of their light](barrel.jpg)

*Every photo shows the real source. Its distance from the center is the time its light needed to reach us. The orange ring is the time when the Earth was born.*

## The idea in plain words

Some giant black holes shoot out a beam of particles at nearly the speed of light. When the beam points at us, we look straight down the barrel. Astronomers call this a BL Lac object. NASA's Fermi telescope has found well over a thousand of them, because they shine in gamma rays.

There is a catch. The jet is so bright that it drowns the galaxy around it, and without the galaxy's own light nobody knows how far away it is. In the Fermi catalogue, hundreds of these jets have no distance at all.

But the galaxy is still there, a faint pattern under the glare. Old stars leave two dark notches in the violet, made by calcium. Gas leaves thin bright lines, and gas between us and the jet leaves thin dark ones. I divided the glare away and looked for these patterns in the public light of the DESI telescope in Arizona and of the Sloan telescopes in New Mexico and Chile.

## What came out

| | DESI light | Sloan light |
|---|---|---|
| Distances I found reported nowhere | 28 | 1 |
| Probable distances | 1 | 1 |
| Lower limits ("at least this far") | 9 | 7 |
| Probable lower limits: weak, but at the same place in both telescopes | 1 | the same 1 |

The light of the nearest one was on its way for 1.9 billion years, the light of the farthest one with a real distance for 7.2 billion years. One of the lower limits is above 9 billion.

For 12 of the 28, DESI's own data table already holds the right number. DESI had it first there. What I add is that somebody looked at the light and connected it with the Fermi jet. For the other 16, DESI's table gives a wrong number, usually close to 1.68, the edge of what its program tries for galaxies.

**Correction, 29 December 2026:** this list had 49 entries. I withdrew J1322.3-0606. A closer look at the light of both telescopes shows only a weak pair of lines and no iron next to it, and that is not enough.

The full list is in [jets.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/jets/jets.csv). The light of all of them, the withdrawn one included, is in these pictures, so that anybody can judge it: [1](evidence_1.png), [2](evidence_2.png), [3](evidence_3.png), [4](evidence_4.png).

## How I know that I am not fooling myself

* **False patterns.** For every jet I also searched for scrambled patterns that belong to nothing in nature. Then I mixed all finds, removed the names and numbers, and read them blind. **All 57 false ones in the DESI light and all 43 in the Sloan light were rejected.**
* **Known distances.** In the DESI round, 26 of the 27 known jets that I read as clear agree with the published distance.
* **A second telescope.** 59 of the jets with a clear DESI distance were also observed by Sloan. Where both teams' numbers agree, Sloan's light shows my pattern in 33 of 36 cases. At places moved at random it shows nothing, 0 of 59.
* **Weak light twice.** For 168 jets with light from both telescopes, at least one answer was too weak to count. In 46 of them both telescopes still point to the same distance. Chance would give fewer than one.

## Distances that cannot be right

If gas darkens the light of a jet, the jet must be behind the gas. That makes some published distances impossible.

* **A new table of 706 Fermi jets** ([Nlowie and others 2026](https://arxiv.org/abs/2607.26175)) comes with the latest Sloan data. For 27 of its 573 distances with the flag "reliable", the same light shows gas farther away than the jet is supposed to be: [list with every line](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/jets/gas_farther_than_the_table_says.csv). 24 of these are firm, 2 likely, 1 doubtful. The authors say themselves that 38.7 percent of their distances miss when they compare with known ones, so please use the table with care. It is a good table in another way: it made the second-telescope test above possible, and it has many distances first.
* **The iron test.** Two dark lines side by side could be a coincidence. Gas that leaves the magnesium pair usually also leaves lines of iron, at places that can be calculated beforehand. The first author of the table suggested looking for them. In 22 of the 27 the pair comes with at least one clear iron line. DESI has usable light of eight of them: six show the gas at the same distance in both telescopes, one shows it only in DESI, and the last is the doubtful one.
* **Why the table goes wrong.** In 12 of the 27, the listed distance puts a line of an ordinary galaxy exactly on a strong line of the far gas. If I move the listed distances at random, that happens for about 2 of 27, and in none of 5,000 trials for as many as 12. It looks as if the program that searched for the galaxy sometimes caught the gas instead. That can be repaired: hide the narrow lines of the gas first, then search again.

![The light of two jets with the lines of the far gas marked](line_check.png)

*Blue: where gas at one single distance must leave its lines. Orange: where the magnesium and iron lines of a galaxy at the listed distance would be.*

* **The Fermi catalogue of jets (4LAC)** lists 11 distances that look wrong to me and that I found corrected nowhere, and five more that others had corrected before: [list](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/jets/listed_distances_that_look_wrong.csv).

This matters because the distances of these jets are used to measure how much starlight fills the universe, and to look for new particles.

## An idea that failed

Gamma rays of very high energy get lost on long ways through the universe. A few jets send photons that should hardly have arrived from their listed distance, and this has been used as a hint for unknown particles. My guess was that many of these jets simply have a wrong distance. I wrote the test down first. The answer: no. Among 48 such jets the listed distances are wrong no more often than among other jets (2 of 10 against 4 of 26 that could be judged, p = 0.54). One case stands: J1132.7+0034 is listed at 1.223 and really is at 0.678, which [Shaw and others had measured in 2013](https://arxiv.org/abs/1301.0323).

## What would make it stronger

A longer exposure with a big telescope for the weak ones, above all J1209.4+7608, J2105.2-5143, J0831.5+1747 and J1927.5+6117. The lower limits need a spectrum in the infrared, where hydrogen would appear.

"Found nowhere" means: not in NASA's NED database, Sloan DR20, the Million Quasars catalogue, the Fermi and 1CGH lists, or the papers I could search on 29 December 2026. If you had one of them before, please tell me and I will put your name next to it.

## Data and credit

DESI Data Release 1, served by NOIRLab's SPARCL. Sloan Digital Sky Survey DR20. Fermi 4LAC-DR3. Photos: DESI Legacy Imaging Surveys. Earlier work I leaned on: [Shaw and others 2013](https://arxiv.org/abs/1301.0323), [Bergeron and others 2011](https://arxiv.org/abs/1008.4468), Paiano and others 2017 to 2021, [Falomo and others 2026](https://arxiv.org/abs/2603.29327). The full log with all rules, in the order they were written, is in [RULES.md](RULES.md), the code in [code](code).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
