import json,csv,collections,numpy as np
P='../../'
F=json.load(open('final.json')); M=json.load(open('ent.json')); n=len(F); T=[r for r in json.load(open('two.json')) if len(r[3])>1 and r[4]==0]; B={x['name']:x for x in json.load(open('birth.json'))}
u=lambda s:f"[{s}](https://www.wis-tns.org/object/{s.split()[1]})"
rep=collections.Counter(x['rep'] for x in F); slow=sum(x['rate']<3 for x in F); one=sum(x['nd']==1 for x in F); hist=[x for x in F if x['nd'] is not None]; night=sum(x['span']<.5 for x in hist)
Y=collections.Counter(int(x['date'][:4]) for x in F); A=collections.Counter(int(m[4][:4]) for m in M)
far=[('(136199) Eris','dwarf planet, almost as big as Pluto'),('(136108) Haumea','dwarf planet shaped like an egg'),('(55636) 2002 TX300','icy body beyond Neptune, broken off Haumea'),('(145452) Ritona','icy body beyond Neptune'),('(55565) Aya','icy body beyond Neptune'),('(2060) Chiron','half asteroid, half comet, with rings, between Saturn and Uranus'),('(137) Meliboea','one of the larger asteroids, about 130 km'),('(5490) Burbidge','carries the name of Margaret and Geoffrey Burbidge, who helped show that stars and supernovae make the elements'),('2018 NB','small rock, 32 million km from the Earth that night')]
rows=[]
for k,w in far:
    z=sorted([x for x in F if x['rock']==k],key=lambda x:x['date']); 
    if not z: print('missing',k); continue
    rows.append(f"| {k} | {w} | {z[0]['dl']:.{0 if z[0]['dl']>=10 else 1}f} | {', '.join(u(x['name']) for x in z)} |")
bd=[]
for r in csv.DictReader(open(P+'birthdays.csv',encoding='utf8')):
    real=f"{r['real_first_ztf']} to {r['real_last_ztf']}" if r['real_first_ztf'] else 'filed '+r['filed']+' (ATLAS, WFST)'; bd.append(f"| {u(r['name'])} | {r['type'] or 'none'} | {r['asteroid']} | {r['asteroid_night']} | {real} | {r['real_brightest'] or ''} |")
L=[a for a in B['AT 2021aief']['L']]; last=L[-1]; print('last of 2021aief',last)
S=f'''# Asteroids in the register of exploding stars

The Transient Name Server is the official register of new lights in the sky. I worked out where the known asteroids stood at the minute of each of its 217,846 entries since 2013. **{n:,} entries turned out to be asteroids that happened to pass by.** Seven of them are the dwarf planet Eris. In {len(T)} cases it took two different asteroids to make one "supernova". And three real supernovae carry the wrong year in their name, because an asteroid was taken for their first light.

![Eris and its seven entries](eris.png)

## Some well-known visitors

| Object | What it is | Distance (Earth-Sun = 1) | In the register as |
|---|---|---|---|
{chr(10).join(rows)}

All {n:,} are in [list.csv](list.csv).

## How does an asteroid get in?

A survey knows that asteroids move. So it usually waits until it has seen a new light twice at the same place. There are three ways around that:

1. **It hardly moves.** Seen from the moving Earth, every asteroid stands still for a few days now and then, and the far ones like Eris always crawl. {slow} of the {n:,} moved less than 3″ an hour. Two pictures half an hour apart show them at the same place.
2. **It was seen only once.** {one} entries rest on a single ZTF picture. Most of them came from ALeRCE, whose program judges a new light from its very first picture, to catch supernovae young.
3. **Two different asteroids.** This one surprised me. On 7 August 2026 the asteroid Fitzsimmons crossed a certain spot, and one night later asteroid 1998 SC61 crossed the same spot, to within a tenth of an arcsecond. Seen twice, same place: [AT 2026zhk](https://www.wis-tns.org/object/2026zhk). It happened at least {len(T)} times. All of them, night by night, are in [two_asteroids.csv](two_asteroids.csv).

![Two asteroids, one entry](two.png)

*The slanted path is Fitzsimmons, which was almost standing still. The small waves come from the turning Earth.*

## Real supernovae with a wrong birthday

Sometimes a star really does explode, years later, at a spot an asteroid once crossed. The register then takes the asteroid as the first sighting, and the supernova gets the asteroid's year. I found {len(bd)} such cases. Three have been confirmed as supernovae of type Ia. That kind rises for about three weeks, not for two years.

![Three supernovae](birthdays.png)

| Entry | Type | Asteroid | Asteroid's night | The real event (ZTF) | Brightest |
|---|---|---|---|---|---|
{chr(10).join(bd)}

This matters for two reasons. Some stars do flare up years before they explode, and people search old data for that. An asteroid at the right spot looks just like it. And an entry with an old year is easy to skip: **AT 2021aief, first really seen on 27 November 2026, was still shining on 24 December** (magnitude 18.9) and has no type yet.

At least 14 more confirmed supernovae have a first date that is more than 200 days too early, but there I find no asteroid. For SN 2020afhf the early point looks like a camera fault, for SN 2022aese it was even a dimming. The names: SN 2013ld, 2017kdk, 2018lqj, 2018lrd, 2018ltk, 2018lyg, 2018lzr, 2018mbr, 2020afhf, 2021aicz, 2022aese, 2022aeyw, 2023aegg, 2023aego, 2025andd. (For 2017kdk, the fifteenth name, I could not check the date myself.)

## How sure is it?

![Offsets, and the same test two days later](target.png)

- **Place.** The usual distance between entry and asteroid is {np.median([x['s'] for x in F]):.1f}″. I counted only those within 2″, with the brightness right to about a magnitude. If I do the same with the asteroids where they stood two days later, about 11 are left instead of 1,741. So roughly ten of the {n:,} may be chance.
- **They were gone the next night.** Of the {len(hist):,} with a ZTF history, {night:,} were seen on one night only. Among 1,428 other ZTF entries that is 8 in 100.
- **Second opinion.** For 31 cases I asked NASA's calculator (JPL Horizons), including Eris, the three supernovae and nine of the doubles. It agreed on all of them. (Meliboea looks 5″ off there, because I asked for the view from Palomar and that picture was taken by MASTER.) SkyBoT in Paris agrees on Eris too.
- **Left out.** One supernova, SN 2019ww, has an asteroid close by that was a hundred times too faint. That is chance. I also left out about 35 entries from telescopes whose location I did not look up, and I did not test comets.
- **I cannot see everything.** The page of a single entry may already carry a remark that it is an asteroid. I only have the public table.

## Is that a lot?

Less than 1 in 100. It was most common in 2019 ({Y[2019]} of {A[2019]:,}) and has been rare since 2024 ({Y[2024]+Y[2025]+Y[2026]} of {A[2024]+A[2025]+A[2026]:,}). Who sent them in: ZTF {rep['ZTF']}, ALeRCE {rep['ALeRCE']}, Pan-STARRS {rep['Pan-STARRS']}, others {n-rep['ZTF']-rep['ALeRCE']-rep['Pan-STARRS']}. This is not meant as blame. Those teams have found tens of thousands of real ones, and speed is what the register is for.

**My own lists** went through the same test. Of about 5,800 ZTF objects in them, none is an asteroid, but six had one as their first or last sighting. In the published entries that point was already cut off. One flare I had thrown out as "not like a supernova" (ZTF19actsuzt) looked odd only because an asteroid had crossed it seven months earlier.

## Check your own

[check.py](check.py) asks SkyBoT which known asteroids were near your place at your minute. It needs only Python and the internet.

```
python check.py 26.3009434 -2.0930966 "2018-09-10 09:04:19"
```

## Has this been done before?

That asteroids get into supernova searches is well known, and every survey filters for them (for example [Carrasco-Davis and others 2021](https://arxiv.org/abs/2008.03309) for ALeRCE). I did not find a count or a list for the register, or anyone who mentions Eris, the double asteroids or these supernovae (search of 26 December 2026). If you know of one, please open an issue and I will credit it.

*Register: state of 26 December 2026. Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed. Orbits: Minor Planet Center, moved through time with the pull of the Sun, the planets and the Moon (JPL ephemeris DE440). Light curves: ZTF through the ALeRCE broker. Checks: JPL Horizons and SkyBoT (IMCCE).*
'''
open(P+'README.md','w',encoding='utf8').write(S); print(len(S)); print(S[:3000])
