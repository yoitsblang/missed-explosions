import json,csv
P='F:/Clusters/nova/holes/'; R='../../hidden_2018/'; S=json.load(open(P+'hpub2.json')); L=list(csv.DictReader(open(R+'list.csv',encoding='utf8'))); old=open(P+'README_r1.md',encoding='utf8').read()
f1=lambda x:f'{x:.1f}'.replace('-','−'); two=old[old.index('## Two at once: H26'):old.index('## How they were found')].strip(); before=old[old.index('## What was known before'):old.index('## The files')].strip()
typed=sum(v for k,v in S['types'].items() if k!='none'); sn=typed-S['types'].get('ILRT',0); nn=[r for r in L if r['round']=='2']; near2=sum(float(r['arcsec_from_centre'])<.7 for r in nn); near1=[r['name'] for r in L if r['round']=='1' and float(r['arcsec_from_centre'])<.7]; kd=S['known_dot']; kp=S['known']-kd.get('no pictures',0); gn=[r['name'] for r in L if r['gaia_dr4_source']]; g1=sum(r['gaia_dr4_source']!='' for r in nn)
beh=S['beh']; T='\n'.join(f"| {r['name']} | {r['ra']} {r['dec']} | {r['brightest_seen']} | {r['explosion_alone_mag']+' ('+r['filter']+')' if r['explosion_alone_mag'] else 'Gaia only'} | {r['arcsec_from_centre']}″ | {r['true_brightness'].replace('-','−')} | {r['photo_test']} | {'yes' if r['gaia_dr4_source'] else ''} | {r['ztf_object']} |" for r in L)
sheets='\n\n'.join(f'![Light curves and photos, page {k}](photos_{k}.jpg)' for k in range(1,-(-len(L)//36)+1))
s=f'''# {S['n']} probable supernovae hidden in the survey's own master pictures

In 2018 the Zwicky Transient Facility (ZTF) in California started to photograph the northern sky every few nights. It finds exploding stars by comparing each new photo with a *master picture* of the same spot, built from photos of the first months. If a star was exploding just then, its light went into the master. From that day on, the survey sees the opposite of an explosion: light that is *missing*, night after night, for years.

This is a list of {S['n']} such places. In each one the light went missing for good, something shone there while the master was made and then faded, and it sits on a galaxy. None is in the official register of new stars (Transient Name Server) or in the other lists named below. The first 95 (H1 to H95) were published here on 25 December 2026. The other {S['new']} came out of a second round, which also looked at the middles of galaxies and at fainter ones.

![Six examples](examples.jpg)

*Left: the master picture, with the explosion in it. Second: the middle value of later photos of the same field. Third: the galaxy. Right: the brightness in the public ZTF data. The marks point at the spot. In the colour picture of H36 a green dot sits on the spot, so that other telescope may have caught it too.*

{two}

## How they were found

1. The ALeRCE broker keeps all public ZTF alerts. I asked it for every object that *began* as missing light, stayed for more than 500 days and never changed much: about 540,000, most of them stars in the Milky Way or errors.
2. Of these I kept the places away from the Milky Way whose nearest Pan-STARRS source is a galaxy, up to 12″ from its centre, with at least 10 detections over more than a year against one master, of which 97 % or more are negative.
3. There had to be a second sign that something shone there at the right time. Either the source fades in the public light curves ({beh.get('fades to the light of its galaxy',0)+beh.get('fades out of sight',0)} of the {S['n']}), or it was brighter in 2018 by just as much light as is missing now ({beh.get('was brighter in 2018 by the light that is missing',0)}), or the Gaia satellite saw a short-lived source at the spot ({beh.get('short-lived source in Gaia DR4',0)}).
4. Anything within 10″ of a known event of that time was taken out, and so were known active galaxies, galaxies with the infrared colour of an active core, and known flaring stars.
5. **The photo test.** I took ZTF photos from the time when it was brightest and subtracted photos taken a year or more later. If a star exploded there, one sharp dot is left. Every one of the {S['new']} new ones had to show it.
6. I looked at every light curve, galaxy and difference. {S['less']} places with a doubt are in [less_certain.csv](less_certain.csv) and are not counted. Among them are a few that kept shining for more than a year or lit up again later.

## Why I think they are supernovae

- **The photos show them.** {S['dot']['sharp dot']} of the {S['n']} leave a sharp dot. Of the first 95, {S['dot1']['sharp dot']} do. For {S['dot1'].get('weak dot',0)} the dot is weak ({', '.join(n for n in S['notdot'] if n not in ('H48','H61','H69'))}) and for {S['dot1'].get('not clean',0)} the difference is not clean (H48, H61, H69), so these nine are less sure than the others. The same test shows a dot for {kd['dot']} of {kp} known events.
- **Another telescope saw {len(gn)} of them.** The Gaia satellite has a source within 0.25″ that was there only for a short time around the right date. These are independent of ZTF: {', '.join(gn)}.
- **The same search finds the known ones.** {S['known']} places passed the same tests and are already in the lists. {typed} of them have a type from a spectrum or a similar judgement: {sn} are supernovae and the other one is an ILRT, a rarer and fainter kind of outburst. None is a flaring star or an active galaxy core.
- **Ordinary sources do not pass.** I put 149 ordinary sources of similar brightness near these places through the fading test. None passed.
- **They are as bright as supernovae.** For {S['abs_n']} the distance of the galaxy is known or can be estimated from its colours. The true brightness is {f1(S['abs'][1])} in the middle, and half of them lie at {f1(S['abs'][0])} to {f1(S['abs'][2])}. Most of these distances are estimates (only {S['spec']} are measured), so single values can be well off. A few gave a value that fits no supernova. There the distance must be wrong, or the event is something else. I left these values out of the table.
- **They came and went once.** The light curves run to 2025. I left out the places that lit up again.

## What is not proven

- There is no spectrum of any of them, and now nobody can take one. They stay *probable*.
- **The middles of galaxies are less certain.** {near2} of the {S['new']} new ones, and {', '.join(near1[:-1])} and {near1[-1]} of the first 95, are less than 0.7″ from the centre of their galaxy. There a star torn apart by the central black hole, or a flare of the core, is also possible. Seven known events so close to a centre passed the same tests and have a type, and all seven are supernovae. But seven is a small number, and the share of such places is larger in my list than among the known ones.
- {', '.join(S['vsx'])} stand in the International Variable Star Index as slowly pulsating stars, from the same computer-made list as the [82 filed as stars](../filed_as_stars/README.md). They flared once and have been still since, so I think that entry is wrong.
- "Not in the lists" means: Transient Name Server (full public list of 26 December 2026, 0:00 UT), Open Supernova Catalog, the SNAD catalogue, the Catalina survey's lists, MASTER, the ZTF Bright Transient Survey, the ZTF team's two public type Ia samples, the catalogue of 12,993 ZTF light curves by Garretson and others (2021) and the CBAT list. The ZTF team may well have some of them in its own files.
- Three galaxies had another, unrelated event years earlier or later: H110 (PTF10jdw, 2010, 6.0″ away), H115 (AT 2025scb, 2.9″) and H190 (AT 2026vtk, 4.6″).
- Do not count them twice: H22 is also in my [Gaia list](../supernovae/README.md) as S216, and 11 of the first 95 are also in the list of supernovae [filed as stars](../filed_as_stars/README.md) (H6, H13, H18, H23, H29, H30, H31, H32, H41, H46, H54). The second round found 12 more of that list again. Those are not counted here.
- A few could be other rare outbursts, or flaring stars of our own galaxy that happen to lie in front of another one.
- The survey's masters only caught what was bright in the first months, so this list says little about how many supernovae were missed in all.

{before}

## The files

| File | What is in it |
|---|---|
| [list.csv](list.csv) | the {S['n']} events with places, dates, brightness, galaxy, photo test, Gaia source |
| [light_curves.csv](light_curves.csv) | the public ZTF brightness measurements, 2018 to early 2020 |
| [less_certain.csv](less_certain.csv) | {S['less']} more that did not make the list, and why |

"Brightest seen" is the brightest moment in the public photos. The real peak may have been earlier. Brightness is that of the explosion alone, without its galaxy.

| Name | Place (J2000) | Brightest seen | Brightness | From the centre | True brightness | Photo test | Seen by Gaia | ZTF name |
|---|---|---|---|---|---|---|---|---|
{T}

## All light curves and photos

Red: red light, green: green light, brown: infrared. The blue bands are the months whose photos went into the master pictures. Then the galaxy in colour (40″ wide), the photo of the time when it shone, a later photo, and the difference.

{sheets}

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: ZTF (Palomar Observatory, Caltech/IPAC), through the ALeRCE broker, the SNAD light curve service and IRSA; Gaia DR4 (ESA/Gaia/DPAC). Galaxy pictures: Legacy Surveys / D. Lang (Perimeter Institute) and Pan-STARRS1 through CDS. Galaxy sizes and distances: Legacy Surveys DR9 and DR10 at NOIRLab's Astro Data Lab. Infrared colours: WISE. Also used: Transient Name Server, Open Supernova Catalog, SIMBAD, VizieR, VSX, Milliquas.
'''
open(R+'README.md','w',encoding='utf8',newline='\n').write(s); print(len(s),typed,sn,near2,near1,len(gn),g1,kd,kp)
