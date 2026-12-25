import json,csv
P='F:/Clusters/nova/holes/'; R='C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/hidden_2018/'; S=json.load(open(P+'hpub.json')); C=json.load(open(P+'cmp.json')); L=list(csv.DictReader(open(R+'list.csv',encoding='utf8')))
rng=lambda q:f'{q[0]:.1f} to {q[2]:.1f}'.replace('-','−'); mid=lambda q:f'{q[1]:.1f}'.replace('-','−'); T='\n'.join(f"| {r['name']} | {r['ra']} {r['dec']} | {r['brightest_seen']} | {r['explosion_alone_mag']} ({r['filter']}) | {r['fades_mag'] or 'out of sight'} | {r['arcsec_from_centre']}″ | {r['true_brightness'].replace('-','−')} | {r['ztf_object']} |" for r in L)
pics='\n\n'.join(f'![light curves]({"curves"}_{k}.jpg)\n\n![galaxies](galaxies_{k}.jpg)' for k in range(1,S['sheets']+1)); near=', '.join(S['near'][:-1])+' and '+S['near'][-1]
open(R+'README.md','w',encoding='utf8',newline='\n').write(f'''# {S['n']} probable supernovae hidden in the survey's own master pictures

In 2018 the Zwicky Transient Facility (ZTF) in California started to photograph the northern sky every few nights. It finds exploding stars by comparing each new photo with a *master picture* of the same spot, built from photos of the first months. If a star was exploding just then, its light went into the master. From that day on, the survey sees the opposite of an explosion: light that is *missing*, night after night, for years.

This is a list of {S['n']} such places. In each one the light went missing for good, the public ZTF photos of 2018 show a source there that fades away, and it sits on a galaxy. None is in the official register of new stars (Transient Name Server) or in the other lists named below.

![Six examples](examples.jpg)

*Left: the master picture, with the explosion in it. Second: the middle value of later photos of the same field. Third: the galaxy. Right: the brightness in the public ZTF data. The marks point at the spot. In the colour picture of H36 a green dot sits on the spot, so that other telescope may have caught it too.*

## Two at once: H26

![H26 and Gaia18bjh](two_at_once.jpg)

On 29 May 2018 the Gaia satellite's alert team reported a new star, Gaia18bjh (AT 2018ceo), in the outskirts of the giant galaxy LEDA 163364. The same ZTF master picture holds a second and stronger one, 11″ away: H26. It was still brightening when Gaia18bjh was already fading, and was brightest around 9 June 2018. So two probable supernovae shone in one galaxy at the same time, or at least in the same direction, and I found only one of them in the lists.

## How they were found

1. The ALeRCE broker keeps all public ZTF alerts. I asked it for every object that *began* as missing light, stayed for more than 500 days and never changed much: about 540,000, most of them stars in the Milky Way or errors.
2. Of these I kept the places away from the Milky Way whose nearest Pan-STARRS source is a galaxy, 0.7″ to 12″ from its centre, with at least 10 detections over more than a year against one master, of which 97 % or more are negative.
3. The source had to fade in the public light curves of 2018: by at least 0.35 magnitudes with high significance, or out of sight. The fade must survive when any single night is taken out.
4. Anything within 10″ of an entry in a list of known events was taken out. {C['listed']} of the places that passed step 3 were such known events.
5. I looked at a picture of every galaxy. {S['less']} places without a clear galaxy, with a star at the spot, or with another doubt are in [less_certain.csv](less_certain.csv) and are not counted.

## Why I think they are supernovae

- **The same search finds the known ones.** {C['listed']} places passed the same tests and are already in the lists. {C['typed']} of them have a type from a spectrum or a similar judgement: {C['sn']} are supernovae and the other one is an ILRT, a rarer and fainter kind of outburst. None is a flaring star or an active galaxy core.
- **Ordinary sources do not pass.** I put {C['ctl']} ordinary sources of similar brightness near these places through the fading test. None passed.
- **They are as bright as supernovae.** For {S['abs_n']} the distance of the galaxy is known or can be estimated from its colours. The true brightness is {mid(S['abs'])} in the middle, and half of them lie at {rng(S['abs'])}. For the known ones it is {mid(C['abs_l'])}. Most of these distances are estimates (only {S['spec']} are measured), so single values can be well off.
- **They sit in the same parts of galaxies.** The middle distance from the centre is {C['off_u']:.2f} times the half-light radius of the galaxy. For the known ones it is {C['off_l']:.2f}.
- **Nothing else is known there.** No match within 5″ in the VSX catalogue of variable stars, the Milliquas catalogue of active galaxies or the Catalina list of variable stars. ALeRCE has no ZTF object at any of these places that began as new light.

## What is not proven

- The search is not finished. Spots right at the centre of a galaxy, and many fainter ones, are still to be tested. The fading test is also picky: only about four in ten of the known supernovae in the harvest pass it, and of the six events from the [Gaia list](../supernovae/README.md) that left missing light only one does (H22 here is S216 there, found twice in two different ways).
- There is no spectrum of any of them, and now nobody can take one. They stay *probable*.
- "Not in the lists" means: Transient Name Server (full public list of 25 December 2026 and the hourly additions of that day up to 19:00 UT), Open Supernova Catalog, the SNAD catalogue, the Catalina survey's lists, MASTER, the ZTF Bright Transient Survey and the CBAT list, on 25 December 2026. The ZTF team may well have some of them in its own files.
- {near} are less than 0.7″ from the centre of their galaxy, so a flare of the core is possible there.
- A few could be other rare outbursts, or flaring stars of our own galaxy that happen to lie in front of another one.
- The survey's masters only caught what was bright in the first months, so this list says little about how many supernovae were missed in all.

## What was known before

That supernovae can sit in ZTF's masters is not my discovery. The ZTF team dealt with it for its type Ia sample ([Dhawan and others 2021](https://arxiv.org/abs/2110.07256)), and the Fink team described the flat negative light curves it leaves behind ([2026](https://arxiv.org/abs/2603.29511)). The SNAD team found unreported supernovae of 2018 in the public ZTF light curves, and noted that for three of them the master held the explosion ([Aleo and others 2021](https://arxiv.org/abs/2111.11555)); events in their catalogue are left out here. I have not found an earlier search that starts from the missing light. If you know of one, or if one of these is on a list I did not check, please open an issue and I will credit it.

## The files

| File | What is in it |
|---|---|
| [list.csv](list.csv) | the {S['n']} events with places, dates, brightness, galaxy |
| [light_curves.csv](light_curves.csv) | the public ZTF brightness measurements, 2018 to early 2020, one filter per event |
| [less_certain.csv](less_certain.csv) | {S['less']} more that did not make the list, and why |

"Brightest seen" is the brightest moment in the public photos. The real peak may have been earlier. Brightness is that of the explosion alone, without its galaxy, in the first 25 days of public photos.

| Name | Place (J2000) | Brightest seen | Brightness | Fades by | From the centre | True brightness | ZTF name |
|---|---|---|---|---|---|---|---|
{T}

## All light curves and galaxies

Red: red light, green: green light, brown: infrared. The blue bands are the months whose photos went into the master pictures. The galaxy pictures are 40″ wide.

{pics}

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: ZTF (Palomar Observatory, Caltech/IPAC), through the ALeRCE broker, the SNAD light curve service and IRSA. Galaxy pictures: Legacy Surveys / D. Lang (Perimeter Institute) and Pan-STARRS1 through CDS. Galaxy sizes and distances: Legacy Surveys DR9 and DR10 at NOIRLab's Astro Data Lab. Also used: Transient Name Server, Open Supernova Catalog, SIMBAD, VizieR.
''')
print('ok')
