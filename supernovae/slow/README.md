# S190: a supernova that hardly faded for a year

[Back to the list](../README.md)

Most exploding stars are gone after a few months. This one lost only half a magnitude in its first 356 days in Gaia's data, and could be followed for 634. I found no report of it as an explosion in the lists I checked.

**Place:** 04 18 43.15 -53 32 41.8 (J2000), in the southern sky, on a small, ragged blue galaxy.
**Gaia DR4 number:** 4779395527741126272.
**Name here:** S190. It has no official name yet.

![light curve, infrared and colours](slow.png)

![before, during, after](photos.png)

Dark Energy Camera, red light. The circle marks Gaia's place, the pictures are 21″ wide. In February 2016 the spot lies on the very edge of the chip, so that photo shows that the light was there, but not exactly how bright.

## What was seen

| | |
|---|---|
| Not there yet | nothing on photos from Chile from 4 December 2012 to 21 January 2014, down to about magnitude 23 |
| Already bright | first Gaia visit, 22 September 2014, G 17.7 |
| Seen from Australia | SkyMapper, 7 and 8 November 2014 (its public catalogue, DR4): g 18.0, r 17.7, 0.1″ to 0.4″ from Gaia's place |
| Hardly changing | G 17.90, 17.89, 17.88, 17.90 between 4 November 2014 and 6 February 2015 |
| After 356 days | G 18.24, half a magnitude fainter than on the first day |
| Seen from Chile | Dark Energy Camera, 6 February 2016 |
| Then the drop | 1.2 magnitudes per 100 days at the end; last Gaia visit 17 June 2016, G 20.5 |
| Gone | photos of 3 and 22 December 2016 and later |
| Infrared glow | the WISE satellite saw a source within 2″ of the spot on 75 of 134 exposures between January 2016 and January 2017, on 3 of 134 before, and on 3 of 66 in the year after, then never again until 2024 |

So three telescopes on the ground and in space saw it in visible light, and a fourth saw its dust glow.

## Why I call it a supernova

- Gaia took a rough colour spectrum on 17 dates. Broad bumps of **hydrogen**, **calcium** and **iron** stand out, and the first two grow from 2014 to 2016. All are shifted to the red by the same amount.
- The shift puts it at a redshift of about **0.035 (0.030 to 0.040)**, roughly 420 to 570 million light years away. I measured the hydrogen bump of 13 known supernovae the same way to see how far off this method is.
- At that distance it shone at about magnitude -18, as bright as a normal supernova, but for a year.
- It has no measurable motion or parallax, so it is not a star of our own galaxy.

## What it may be

An ordinary supernova is powered by radioactive cobalt, which fades by about 1 magnitude per 100 days. This one faded by 0.12. Something kept feeding it. The slow fade, the strong calcium, the late infrared glow (warm dust) and the bluer and bluer colour fit **a star that exploded into gas it had thrown off earlier**. The crash of the debris into that gas makes the light.

**Compared with iPTF14hls**, the famous "star that would not die", which Gaia also recorded in the same months: this one lasted about as long, sits at about the same distance and also lives in a small galaxy. But iPTF14hls went up and down at least five times and stayed red. This one faded smoothly and turned bluer, and its calcium is much stronger. So it is as long-lived, not the same kind. Closer relatives are probably strongly interacting supernovae such as SN 2005ip or SN 1988Z.

## What is not certain

- **When it exploded.** Between 21 January and 22 September 2014. It may have been brighter before Gaia first looked.
- **What kind of star.** Probably a heavy star whose core collapsed. A white dwarf that exploded inside hydrogen gas (type Ia-CSM) is possible too. I would put that at about one in seven.
- **Narrow lines**, the classic sign of such a crash, are too fine for Gaia's spectra. So I can't call it "type IIn".
- **The infrared brightness.** A very bright infrared star 61″ away spreads its glare over the spot, so I give only how often the source was seen, not how bright it was.
- **Rare, not unique.** iPTF14hls was one of 631 hydrogen-rich supernovae in its survey. Long-lived supernovae that hit gas are uncommon, but several are known.
- **The galaxy has no measured distance.** One spectrum of it (it is about magnitude 19) would settle the distance.
- Not checked: The Astronomer's Telegram, ASAS-SN, Catalina, and the catalogue of the WISE Transients Project, which was not public yet. That last one is where the infrared glow may already have been noticed.

A separate checker was set on this one to break it. It gave 97 % for a real supernova, made me drop the words "core collapse", "type IIn" and "like iPTF14hls", and found the SkyMapper photos.

## Gaia itself calls it a possible quasar

The spot is not new to every catalogue. Gaia's own computer put it on its lists of quasar candidates, in 2022 with a wrong distance and in December 2026 with a redshift of 0.038. A quasar does not appear from nothing and vanish again, and this one sits off the centre of a small galaxy. When I checked, 42 of the 183 other events then in this collection were on the same list (it has grown since), and so is iPTF14hls, a proven supernova. So the label only says "not an ordinary star". I found no report of it as an explosion.

## How it was done

Light curve and spectra: Gaia Data Release 4 (epoch photometry and epoch spectra, visits with at least 5 good chips). Photos: Dark Energy Camera, NOIRLab archive. SkyMapper Southern Survey DR4. Infrared: NEOWISE single exposures, IRSA. Lists checked for an earlier report: the Transient Name Server (217,852 entries, file of 25 December 2026) and the Open Supernova Catalog, nothing within 15 arcminutes at any date; CBAT, OGLE, MASTER, Rochester 2013 to 2018, and published tables of tidal disruptions and infrared outbursts, no match.

Files: [visits.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/slow/visits.csv), [infrared.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/supernovae/slow/infrared.csv), scripts in [code](code).

This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). It also uses data from NOIRLab's Astro Data Archive, the SkyMapper Southern Survey, NEOWISE (NASA/JPL-Caltech) and the DESI Legacy Imaging Surveys.

No professional astronomer has checked it yet. Corrections are welcome: open an issue.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
