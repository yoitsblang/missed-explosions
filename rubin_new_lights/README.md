# New lights from the Rubin Observatory

The Vera C. Rubin Observatory in Chile sends out public alerts about everything that changes in its pictures. On 27 December 2026 I went through them for new lights that nobody had reported, and Brandon Lang reported 37 to the official register (the Transient Name Server). **36 of them got a new name through these reports.** One, AT 2026arqw, had been named through someone else's report shortly before.

All 37 were in the public files of the register the same evening. They are **probable supernovae**. None has a spectrum, so the type of every one is unknown.

**29 December 2026: nine more**, AT 2026asre to AT 2026asrm, all named through these reports. They come from the alerts of 26 to 29 December (the earliest was already there on 19 December), picked by the same rules, but this time only lights seen on **two or more different nights** were taken (2 to 4 sightings over 1 to 10 days). Lights close to the plane of the Milky Way were left out, because most of those are flaring stars in our own galaxy.

![Six of them, before and now](before_and_now.png)

*Left: colour photo from before. Middle: Rubin's reference picture of the boxed part. Right: the same part when the light was there.*

## The list

[rubin_new_lights.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/rubin_new_lights/rubin_new_lights.csv): name, Rubin number, place, first and brightest measurement, how often it was seen, and what was at that spot before.

- **31 from 19 to 27 December.** All but one were seen only two to four times. That is thin, and some may turn out to be something else.
- **9 of 29 December** (AT 2026asre to asrm). Four of them have nothing at all at their place in Rubin's older picture.
- **6 from late October to December** (AT 2026arta, artb, artd, arte, artf, artg). They were followed for 15 to 38 days, on 3 to 9 different nights, and changed slowly as supernovae do.

![Light of the six from autumn](light_curves.png)

## How they were picked

1. All alerts that the broker Fink tagged as likely supernovae: about 17,000 objects from 15 November on, the months before as well.
2. The new light must be at least 1.8 times as bright as everything that was at that exact spot before. Without this rule nearly all bright "new" lights were flickering quasars: in the newest southern strip 471 of 761 were known to Gaia as quasars and 105 as stars.
3. Seen at two or more separate moments (24 minutes or more apart), not moving. Near the plane of the planets, lights of a single night were dropped, because almost all of them are asteroids.
4. No star or quasar of Gaia DR4 within 1.5 arcseconds, no match in the lists of variable stars and quasars.
5. Not in the register, checked against its public files up to 20:50 UT the same day. Nine of the first forty dropped out here, reported by others within the hour before.
6. A look at every picture. One candidate of autumn was left out because it flickered.

The summer alerts (June to early August) gave nothing that passed.

## What would make it more convincing

A spectrum, or more nights. Rubin comes back to the same places, so most of these will show within weeks whether they fade like a supernova.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: NSF-DOE Vera C. Rubin Observatory alerts through the [Fink](https://fink-portal.org) broker, Gaia DR4 (ESA/Gaia/DPAC), Transient Name Server. Photos: DESI Legacy Imaging Surveys (DECam).
