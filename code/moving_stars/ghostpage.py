import json,csv,math,collections
D='../../'; O=json.load(open('ghosts2.json')); N=json.load(open('names.json')); R=json.load(open('track.json'))
W=csv.writer(open(D+'fast_stars.csv','w',newline='',encoding='utf8')); W.writerow('gaia_dr3 ra_2016 dec_2016 pmra_mas_yr pmdec_mas_yr G'.split()); k=0
for l in open('pm500.csv'):
    p=l.rstrip('\n').split(',')
    if p[0]=='source_id': continue
    W.writerow([p[0],f'{float(p[1]):.6f}',f'{float(p[2]):.6f}',f'{float(p[3]):.1f}',f'{float(p[4]):.1f}',f'{float(p[6]):.2f}' if p[6] and p[6]!='null' else '']); k+=1
FL={'AT 2020fx','AT 2021cub','AT 2023rbs'}
def ver(o):
    if o['tns'] in FL: return 'brighter than the star, probably a real flare'
    if o['pm']>=.5: return 'the star itself' if not(o['dm']>1 and o['pm']<1) else 'probably the star itself'
    return 'slow star, not decided'
O.sort(key=lambda o:-o['pm']); W=csv.writer(open(D+'list.csv','w',newline='',encoding='utf8')); W.writerow('register_name,register_type,date,ra_deg,dec_deg,filter,register_mag,reported_by,gaia_dr3,star_names,arcsec_per_year,star_mag_in_that_filter_estimated,gaia_G,distance_light_years,arcsec_from_star_on_that_day,verdict'.split(','))
for o in O: W.writerow([o['tns'],o['type'],o['date'],o['ra'],o['dec'],o['filt'],o['mag'],o['grp'],o['gaia'],'; '.join(N[o['gaia']]),o['pm'],round(o['star'],1) if o['star']==o['star'] else '',round(o['G'],2) if o['G']==o['G'] else '',round(3261.6/o['plx'],1) if o['plx'] and o['plx']>1 else '',o['sep'],ver(o)])
F=[o for o in O if o['pm']>=.5]; n=len(F); g=collections.OrderedDict()
for o in F: g.setdefault(o['gaia'],[]).append(o)
me=[o for o in F if o['tns'] not in FL]; ns=len({o['gaia'] for o in me}); print(k,'n',n,'stars',len(g),'ghosts',len(me),'on',ns,'slow',len(O)-n)
X={'3864972938605115520':'red dwarf, one of our nearest neighbours','35227046884571776':'red dwarf with planets','3098328182579892096':'red dwarf','3139847906307949696':'red dwarf with planets','6412596012146801152':'pair of brown dwarfs','3519785523672576384':'red dwarf','3022956969731332096':'white dwarf','2611561706216413696':'white dwarf','2441630500517079808':'red dwarf with planets'}
L=[]
for s,E in g.items():
    if s in X or len(E)>2:
        E=sorted(E,key=lambda e:e['date']); nm=', '.join(N[s][:2]) or 'Gaia DR3 '+s; z=len(R[s]['on']) if s in R else 0
        L.append((E[0]['plx'],f"| {nm} | {X.get(s,'')} | {3261.6/E[0]['plx']:.1f} | {E[0]['pm']:.1f}″ | "+', '.join(f"[{e['tns']}](https://www.wis-tns.org/object/{e['tns'].split()[1]})" for e in E)+f" | {z or ''} |"))
L.sort(key=lambda t:-t[0]); T='\n'.join(l for _,l in L); c=collections.Counter({'ALeRCE':'ZTF','ANTARES':'ZTF','YSE':'Pan-STARRS'}.get(o['grp'],o['grp']) for o in me); print(c); ex=[o for o in me if o['pm']>=1]; w=sum(abs(o['dm'])<=.8 for o in me); print('within .8',w,'pm>=1',len(ex),len({o['gaia'] for o in ex}))
sz=sum(len(r['on']) for r in R.values()); print('ztf names',sz,'stars with names',sum(bool(r['on']) for r in R.values()))
open(D+'README.md','w',encoding='utf8',newline='\n').write(f'''# Nearby stars in the list of new lights

The Transient Name Server is the official register of new lights in the sky: supernovae, flares, torn stars. **I found that {len(me)} of its entries are no new lights at all. They are {ns} ordinary nearby stars that moved.** Among them are some of the closest neighbours the Sun has: Wolf 359 stands in the register three times, Teegarden's Star four times.

![Four stars and their tracks](tracks.jpg)

*Pictures from 2010 to 2014 (Pan-STARRS1), with the star still at its old place. White line: its path, from Gaia's measurements, with a tick for each year (every second year for Luyten's Star). Yellow: entries in the register. Blue: every place where ZTF gave the star a new name.*

## How it happens

Stars move. For most of them it takes centuries to notice, but a few near ones cross the sky by several arcseconds a year. A survey finds new lights by comparing tonight's photo with an old one. A fast star has left its old place in the meantime. So at the new place there is a light that was not there before, and the computer says: new. ZTF gives a new name to everything more than about 1.5″ from the last place, so Wolf 359 has collected {len(R['3864972938605115520']['on'])} ZTF names along its path, Teegarden's Star {len(R['35227046884571776']['on'])}. For {sum(bool(r['on']) for r in R.values())} of the fast stars I found {sz} such names. Nearly all of them never reached the register. A few slipped through.

It is a known trap, and the surveys filter for it. {len(me)} among 218,000 entries is very little. Still, somebody may point a telescope at one, or count them among the unsolved cases: all {len(me)} stand there without a type.

## The best-known ones

| Star | What it is | Light-years | Moves per year | In the register as | ZTF names on its path |
|---|---|---|---|---|---|
{T}

All of them, with the slower ones, are in [list.csv](list.csv).

## How sure is it?

- **Place.** I took all 283,000 stars in Gaia DR3 that move faster than 0.12″ a year, wound each one to the day of the entry, and looked for entries within 2″. For stars faster than 0.5″ a year I find {n}. The typical miss is 0.3″. When I shift the sky by 90″ I find 0. When I let the stars move the wrong way I find 3.
- **Brightness.** The "new light" is as bright as the star, over a range of 12 magnitudes. {w} of the {n} agree within 0.8 magnitudes:

![Brightness of the star and of the new light](brightness.png)

- **Three are different.** AT 2020fx, AT 2021cub and AT 2023rbs were 2 to 6 magnitudes brighter than the star. Those are probably real: small red stars do flare up like that. The register already calls AT 2020fx a variable star. They are not counted among the {len(me)}.
- **A few reddest ones** look up to 1.5 magnitudes fainter than I expect, because I estimate their red brightness from Gaia's colours and that gets rough there. The several entries of one star agree with each other. In a few others the star had moved only a little, so just part of its light counted as new.
- Another {len(O)-n} entries lie on stars that move between 0.2 and 0.5″ a year. There I cannot say without a closer look whether the star moved or flared. They are in the list as "not decided".

Who sent them in: {', '.join(f'{a} {b}' for a,b in c.most_common(4))}, others {sum(c.values())-sum(b for _,b in c.most_common(4))}. This is not meant as blame. It takes a list of fast stars, wound to the right day, to see it.

**My own lists** went through the same check: none of the roughly 2,000 candidates on the other pages sits on a fast star.

## Check your own

[check.py](check.py) tells you whether a fast star was at your place on your day. It needs only Python and the file [fast_stars.csv](fast_stars.csv) ({k:,} stars).

```
python check.py 164.0938 6.9961 2024-10-10
```

## Has this been done before?

That moving stars fool this kind of search is well known, see for example [Springer and others 2024](https://arxiv.org/abs/2403.09771), who built a method to tell moving from changing. I did not find a list of the ones in the register (search of 26 December 2026). The page of a single entry may carry a remark that I have not seen. If you know of an earlier list, please open an issue and I will credit it.

*Register: state of 26 December 2026. Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed. This work has made use of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Also ZTF through the ALeRCE broker, Pan-STARRS1, the Fifth Catalogue of Nearby Stars (CNS5), the LHS catalogue, the 10 parsec sample.*
''')
