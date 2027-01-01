# The thrown-away sky: aurora, floating nitrogen and street lamps inside a galaxy survey

When a telescope takes the spectrum of a galaxy, it also catches the glow of our own air. That glow is measured and subtracted, because nobody who studies galaxies wants it. The Sloan Digital Sky Survey, one of the largest maps of the universe ever made, keeps the subtracted part in an extra column of every public file. The column is called "sky".

I read this column for 8,276 observations from 3,349 nights, 2000 to 2025.

![The storm of 31 March 2001](storm_2001.png)

## 1. A great aurora over New Mexico

On the night of 30 to 31 March 2001 one of the strongest magnetic storms of recent decades hit the Earth. The telescope at Apache Point stands at 33 degrees north, as far south as Casablanca. It worked through the night and took 18 exposures of galaxies, and most of them hold the light of the aurora.

- The red light of oxygen at 630 nm rose to **147 times** its normal strength at 11:58 PM local time. That is roughly 12 kilorayleigh, about the level where a dark-adapted eye begins to notice red light. It was so bright that it overloaded the camera, so the number comes from its weaker partner line at 636 nm.
- It halved within 36 minutes, and came back once more at 3:25 AM.
- The spectrum shows more than 20 lines and bands of the storm, among them ionized nitrogen (500, 568 nm) and ionized oxygen (415, 465, 732 nm). Such lines need hard hits by fast particles.

The storm itself is well known, and people saw it as far south as Texas. For this night I found no log of the observers. On other storm nights they did notice: their logs mention a red glow in the north on 29 October and 20 November 2003, and "bright lines attributable to aurora (!!)" on 8 November 2004.

## 2. Two kinds of blue light in one night

![Sunlight sweeps through floating nitrogen](blue_2001.png)

Blue and violet auroras come from nitrogen molecules that have lost an electron. In May 2024 people in Japan photographed them hundreds of kilometers high, and two teams explained them differently. [Kataoka and colleagues](https://www.nature.com/articles/s41598-024-75184-9) say that the storm lifts such ions so high that the Sun, still below the horizon, lights them up. [Nanjo and Shiokawa](https://link.springer.com/article/10.1186/s40623-024-02090-9) point out that some of the blue light came from about 150 km below the sunlit region, so sunlight cannot explain all of it.

The night of 2001 contains **both kinds, hours apart**:

| | Around midnight | Before dawn |
|---|---|---|
| Sunlight on the air above the telescope | none | down to 760, 610, 440, then 320 km |
| Lines of ionized nitrogen and oxygen atoms | strong | almost gone |
| Share of vibrating molecules (v=1 to v=0) | about 0.13 | about 0.26 |
| Temperature from the shape of the band | about 2,700 K | about 4,000 K |
| What it looks like | a rain of fast particles | floating ions lit by the Sun |

Before dawn the violet light grew step by step as the edge of the sunlight sank. On 449 exposures from quiet nights I measured how strong it normally is at each height. The storm was 8 to 21 times above that. On three more storm passages it also rose above every quiet exposure: 1 April 2001, 9 November 2004 and 10 November 2004.

**The new number is how the ions thin out with height.** Every 264 km higher there are 2.7 times fewer of them (between 252 and 276 km). The dawn of 10 November 2004 gives 294 km (256 to 341). Three weaker passages have only two or three usable heights and scatter between 120 and 390 km. At dusk on 1 April 2001 the edge of the sunlight moved up instead of down, and the light faded instead of growing, as it should.

From the brightness I get very roughly 100 to 700 ions in each cubic centimeter between 760 and 320 km. For May 2024 the team of Kataoka estimated about 30 from photographs. Mine can be wrong by a factor of two or more.

Sunlight scattered by nitrogen ions has been known for a century. I found no earlier report that measures it in the spectra of a galaxy survey, or a thinning height for such a storm. "I found none" is not a proof.

## 3. The street lamps change

![Street lamps](lamps.png)

Street lamps with sodium have their own fingerprint, two pairs of lines at 498 and 568 nm that no natural night glow has. In 2013 they were at their brightest. Then they fell, to a half by 2019 and to **about a quarter by 2024**. The old mercury lamps (546 nm) went the same way.

This is the time when the cities around the telescope began to swap their lamps for white LEDs. El Paso replaced [more than 10,600 sodium lamps](https://comptroller.texas.gov/programs/seco/docs/led-streetlight-retrofit.pdf), Las Cruces finished its [first 2,700](https://ledinside.com/news/2017/1/new_mexico_completes_first_phase_of_las_cruces_streetlight_project) at the start of 2017. In the picture below a faint blue band near 450 nm appears at the bottom, the color of white LEDs.

I checked that the telescope did not simply look elsewhere: until 2019 the fall is the same for looks to the north, to the south, straight up, and in winter only. The natural glow of the air got brighter in the same years, not fainter, so it is not a fault of the brightness scale. Before 2010 the survey used another instrument, and those bars can be off by 30 %.

This does not say that the sky got darker. LEDs have no sharp lines, so their light hides in the background.

## 4. 25 years in one picture

![25 years of night sky](carpet.png)

Every row is a few neighboring nights. The black dots in the oxygen line from 2010 to 2017 are gaps in the data. The thin violet dash at the left edge near the top is the storm of section 1.

## 5. What failed

I wanted to turn this into a storm detector, and it did not work.

- **First rule** (red oxygen at least 5 times normal), tried on the nights until 2020: 12 of 43 bright nights followed a magnetic storm, where luck gives 6. Too weak. The red glow changes that much without any storm.
- **Second rule** (9 times normal), written down before I looked at the storm index of the newer nights: 3 of 7 nights followed a storm. I had asked for a result that luck reaches less than once in 100 tries. Luck reaches this one 6 to 10 times in 100. **Not proved.**
- Afterwards I saw why: five of the seven were taken in twilight, when the red line is strong by itself.
- Great storms can also be missed. On 10/11 October 2024 the red line was 8.8 times normal, on 11/12 May 2024 it was not raised at all. The telescope looks at one small patch of sky, and the aurora can be somewhere else.

## How sure is this?

- **Certain:** the light of the storm on 31 March 2001 is in the data, with all its lines. Anyone can check it in minutes.
- **Well supported:** sunlight on floating ions before dawn. It is far above quiet nights, it follows the edge of the sunlight at dawn and at dusk, the particle lines are missing, and the molecules spin and vibrate more.
- **Rough:** the temperatures (the steps I tried are 500 to 700 degrees apart), the number of ions, and the assumption that the cloud did not change during the hour in which the sunlight swept through it.
- **Likely, not proved:** that the lamp swap in the cities is the reason why the sodium lines fade. The timing fits; I did not have the lamp counts of every town.

## Who did what before

The survey's own observers saw some of these auroras and wrote them in their logs. [Hart 2019](https://ui.adsabs.harvard.edu/abs/2019PASP..131a5003H) used the same sky column for the long-term glow of oxygen, sodium and hydroxyl; I could read only the summary. [Sharpee, O'Neill and Slanger 2008](https://zendy.io/title/10.1029/2007ja013010) studied the great storms of October 2003 in sky spectra of a telescope in Chile. The value for how much sunlight one ion scatters is the one Kataoka's team uses.

Data: [Sloan Digital Sky Survey](https://www.sdss.org), public releases 17 and 20, single exposures from the mirror at NERSC. Storm index Dst: World Data Center Kyoto, through NASA's OMNI files.

## Files

- [height_profile.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/thrown_away_sky/height_profile.csv): the violet light at each height, five storm passages
- [twilight_control.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/thrown_away_sky/twilight_control.csv): all exposures at dusk and dawn, quiet and stormy
- [bands.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/thrown_away_sky/bands.csv) and [bands.png](bands.png): the shape of the nitrogen bands in the storm, measured (black) and calculated (red)
- [lamps_per_year.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/thrown_away_sky/lamps_per_year.csv): the street lamps
- [sky_lines.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/thrown_away_sky/sky_lines.csv): 13 lines and 6 pieces of background for all 8,276 observations, free for anyone to use
- [code](code): the programs

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
