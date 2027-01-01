# Three lights that stayed on for most of a year

A normal supernova is bright for a few weeks and has mostly faded after three months. These three did not behave like that. One stayed bright for at least nine months, one for at least seven, and one lost most of its light within weeks and then glowed on faintly for more than a year. All three were caught in 2018, in the master pictures that the Zwicky Transient Facility (ZTF) built in its first months. That is why its alert system only ever saw them as missing light (see [hidden_2018](../hidden_2018/README.md)). I could find none of them on any list.

![Light curves](light_curves.jpg)

*The extra light after the galaxy is taken off, in groups of eight days. Green, red and brown dots: ZTF in green, red and near-infrared light. Black strokes on top: passes of the Gaia satellite on which it saw a source there. Grey crosses: passes on which it did not. Right: the galaxy in colour, 40″ wide.*

![Photos](photos.jpg)

*ZTF photos in red light. Left while it shone, middle a year or more later, right the difference.*

## The three

| | ZTF19abdcamt | ZTF19abydehy | ZTF20aboekxt |
|---|---|---|---|
| Place (J2000) | 00:29:56.59 +39:55:02.3 | 02:53:59.91 +25:22:33.9 | 23:53:01.56 −03:34:07.8 |
| Started | between 30 January and 18 May 2018 | between 20 March and 11 July 2018 | between 4 June and 6 July 2018 |
| Brightest (extra light, green) | magnitude 19.8 | magnitude 20.3 | magnitude 20.0 |
| Stayed above half of that | at least until 26 February 2019 | at least until 20 February 2019 | some weeks |
| Gone | early 2020 | mid-2019, with a weak rest until early 2020 | between late 2019 and mid-2020 |
| Where in its galaxy | at the centre, within 0.2″ | about 0.6″ to 1″ beside the centre | about 1″ beside the centre |
| Gaia DR4 source | 380859733963701632 | 113685108562151168 | 2447345796318815616 |

**ZTF19abdcamt** had two humps of the same height, around June 2018 and around the turn of the year, with a shallow dip in between. Then it dropped to a third within about ten weeks and faded away over the rest of 2019. Its colour hardly changed in all that time: about equally strong in green and red light. Its light in ZTF's near-infrared filter was stronger, and in the fading tail almost twice as strong as the red. The galaxy was quiet before (30 nights of the Palomar Transient Factory between November 2012 and October 2014) and has been quiet since (more than 1,800 measurements from mid-2020 on, on average less than 1 microjansky above zero). The Sloan survey estimates its redshift at 0.16 ± 0.05, about two billion light-years. The light then had a true brightness of about −19.7, as bright as a supernova at its peak, but for nine months.

**ZTF19abydehy** grew slowly brighter for four to five months, by about half, and was brightest around the end of 2018. It sits beside the centre of a faint galaxy, so a black hole in the middle is not the cause. Nobody has measured how far away the galaxy is.

**ZTF20aboekxt** began like a usual supernova. ZTF caught the rise in July 2018. Its green light fell to a fifth within about six weeks. But then the fading almost stopped. A year later, in July and August 2019, the photos still show a dot at the same place, with about a quarter of the light of the peak. It sits beside the centre of a small blue galaxy whose distance is open: two estimates from its colours disagree.

## What they may be

Supernovae that last this long are known but rare. In most of them the exploded star runs into gas that it threw off earlier, and the crash keeps the light on. [SN 2015da](https://arxiv.org/abs/1908.08580) is a well-studied one. [iPTF14hls](https://arxiv.org/abs/1711.02671) stayed bright for almost two years with several humps, and nobody is sure why. ZTF19abydehy and ZTF20aboekxt could be of this kind.

ZTF19abdcamt is at the very centre of its galaxy. So it can also be a star torn apart by the giant black hole there, or a flare of a black hole that is usually quiet. [AT 2018fyk](https://arxiv.org/abs/1903.12203), a torn star, stayed flat for a while and then dropped again. [Wiseman and others](https://arxiv.org/abs/2406.11552) collected eleven bright, long flares in galaxy centres. All eleven also glowed in the mid-infrared. The WISE satellite shows no clear change here, but this galaxy is at the limit of what it can see. The infrared colour of the galaxy (W1−W2 = 0.1 ± 0.2) speaks against a black hole that feeds all the time. The strong near-infrared light could be the red line of hydrogen, which falls into that filter at the estimated distance. That would fit both, a supernova in dense gas and a black hole.

## What is not proven

- There is no spectrum of any of them, as far as I know, and now nobody can take one. A spectrum of the three galaxies would still give the distances, and would show whether the core of the first one is active.
- A core that is almost always asleep and flares once in a decade cannot be ruled out for ZTF19abdcamt.
- There is a gap in the data each spring, when the Sun is in the way. The dates of the drops are uncertain by that much.
- "On no list" means: nothing within 60″ in the Transient Name Server (26 December 2026), the Open Supernova Catalog and the other lists named in [hidden_2018](../hidden_2018/README.md), and nothing in VSX and Milliquas. SIMBAD did not answer. The three also stand in my own list of [less certain holes](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_2018/less_certain.csv).

## One that did not make it

A fourth light, **ZTF19aasckyb** (16:38:02.93 +42:54:16.0), looked best of all: flat for half a year in 2018, then a smooth fade over a year. But a public spectrum of its galaxy exists, taken by the [DESI](https://data.desi.lbl.gov/doc/releases/dr1/) survey in June 2021. It shows a broad line of magnesium at a redshift of 0.950. So the light comes from a faint quasar, a black hole that feeds all the time, more than seven billion light-years away. In 2018 it was about four times as bright as in the years after. Quasars do flare now and then, so this is no lost supernova.

If you know of an earlier report of one of these, please open an issue and I will credit it. The measurements are in [measurements.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/slow_lights/measurements.csv).

---

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: public ZTF light curves and photos (IRSA, SNAD), Gaia DR4 (ESA/Gaia/DPAC), Palomar Transient Factory (IRSA), SDSS, Pan-STARRS1, WISE, DESI DR1. Colour pictures: Pan-STARRS1 through CDS and Legacy Surveys / D. Lang (Perimeter Institute).
