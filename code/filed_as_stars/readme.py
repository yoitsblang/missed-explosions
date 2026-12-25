# page for repo/filed_as_stars/README.md, all numbers from the files
import json,csv,os,sys,collections; sys.path.append('F:/Clusters/nova/holes'); sys.path.append('F:/Clusters/nova/holes/sr'); import fsel,numpy as np
P='F:/Clusters/nova/holes/'; D='repo/missed-explosions/filed_as_stars/'; S=json.load(open(P+'sr/fpub.json')); R=json.load(open(P+'sr/shape.json')); H=json.load(open(P+'sr/listed.json')); O={o['id']:o for o in json.load(open(P+'sr/pool.json'))}; L=list(csv.DictReader(open(D+'list.csv',encoding='utf8'))); num=lambda x:f'{x:,}'
# timing check
T=[r['tp'] for r in R.values() if r and r['k']=='single' and r['sn']>=8]; inn=sum(t<58665 for t in T); late=len(T)-inn
# type check of the listed ones
import re; ty=collections.Counter(); amb=0
for i,h in H.items():
    if not(R[i]['k']=='single' and R[i]['sn']>=8): continue
    t=next((m.group(1) for x in h for m in [re.search(r'(SN I\S*|SN$|SLSN\S*|\bI[abc]\S*|\bII\S*|TDE\S*|AGN|CV|LBV|ILRT)\b',x)] if m),None); ty['none' if not t else 'SN' if t[0] in 'SI' and t!='ILRT' else t]+=1
# subtraction controls
BR=json.load(open(P+'sr/brt_pool.json')); BR.update(json.load(open(P+'sr/brt.json'))); clean=lambda i:not any(b[0]<10.5 or (b[0]<14.5 and abs(b[2])<4 and 8<abs(b[1])<30) for b in BR.get(i,[])); typed_sn=lambda i:any(re.search(r'\b(SN I\S*|I[abc]\S*|II\S*|SLSN\S*)\b',z) for z in H.get(i,[]))
g=lambda f,ok:[json.load(open(P+'df/'+x)) for x in os.listdir(P+'df') if x.startswith(f) and x.endswith('.json') and clean(x[2:-5]) and ok(x[2:-5])]
K=[x for x in g('K_',typed_sn) if x['k']=='ok']; E=[x for x in g('E_',lambda i:True) if x['k']=='ok']; kg=sum(map(fsel.good,K)); eg=sum(map(fsel.good,E)); kc=[x['core'] for x in K if fsel.good(x) and x.get('core') is not None]
C=dict(inn=inn,late=late,ty=dict(ty),k=[kg,len(K)],e=[eg,len(E)],kc=round(float(np.median(kc)),2) if kc else None,curves=len(R),pool=len(json.load(open(P+'sr/order.json')))); json.dump(C,open(P+'sr/checks.json','w')); print(C); print(S)
typed=sum(v for k,v in ty.items() if k!='none'); m=lambda x:str(x).replace('-','−')
X3=''.join(f', {v} '+{'TDE':'are stars torn apart by a black hole (TDE)','AGN':'are active cores'}.get(k,k) for k,v in ty.items() if k not in('SN','none')); WJ=json.load(open(P+'wise.json')); ID=[r['filed_as'].replace('ZTF J','ZTFJ') for r in L]; w=[WJ[i] for i in ID if WJ.get(i) and WJ[i][0] and WJ[i][1] and WJ[i][2]<=.25]; WI=(sum(x[0]-x[1]>=.8 for x in w),len(w)); assert S['again']==0,S['again']; HB=f"- **Many left a hole behind.** ZTF's master pictures were made in 2018, some with the explosion still in them. For {len(S['holes'])} of the {S['n']} the survey later reported *missing* light at the spot, and for none of them new light again, up to December 2026.\n" ; F1=dict(name=L[0]['name'],core=L[0]['arcsec_from_galaxy_core']); assert L[0]['filed_as']=='ZTF J144827.41+001204.9',L[0]
odd=(' For '+' and '.join([', '.join(S['odd'][:-1]),S['odd'][-1]] if len(S['odd'])>1 else S['odd'])+' the estimated distance would give a brightness that does not fit, so I left the value out. The galaxy at the spot may lie far behind the explosion, or it was something rarer.') if S['odd'] else ''
ex=' and '.join([', '.join(S['ex'][:-1]),S['ex'][-1]]); mm=[r for r in L if r['redshift']]
BP=json.load(open(P+'sr/brt_pool.json')); BP.update(json.load(open(P+'sr/brt.json'))); OR=json.load(open(P+'sr/order.json')); cl=[i for i in OR if i in BP and clean(i)]; GL=len(OR)-len(cl); done=sum(i in R for i in cl); part=f"So far I have looked at {num(done)} of the other {num(len(cl))} light curves, so this list will grow." if done<len(cl)-50 else ''
AH=S['alsoH']; dup=f" {len(AH)} of them I had already published as [holes in the survey's master pictures](../hidden_2018/README.md): "+', '.join(f'{a} is {b}' for a,b in AH)+f". So {S['n']-len(AH)} are new here." if AH else ''
t=f"""# {S['n']} probable supernovae filed as variable stars

In 2020 a computer went through the public data of the Zwicky Transient Facility (ZTF) and made a list of stars that pulsate. It is a very useful list of more than 780,000 stars, with 1.4 million "suspected" ones in a second table. But a star that explodes once also gets brighter and fainter. The computer took some explosions for the slow swing of a red giant and gave them a period, such as "247.88 days". {S['types'][0]} of the {S['n']} on this page come from the first table, and {S['vsx']} are in the International Variable Star Index today as such stars. The other {S['types'][1]} come from the second.

As far as I can tell they are not stars of our own galaxy. Each one is a new point of light on another galaxy. It flared once, faded, and nothing has happened there since. I found none of them in the lists of supernovae named below.{dup}

![Examples](examples.jpg)

*Left: photos from 2018. Second: photos from a later year. Third: the difference, where only the new light is left. Fourth: the galaxy in colour. Right: the brightness in the public ZTF data, in green, red and infrared light. ({ex})*

## The brightest: {F1['name']}

{F1['name']} went off in the galaxy SDSS J144827.42+001204.8, about 370 million light-years away. This distance is measured. It was already there on the first public photos of the place, on 26 March 2018, at about magnitude 17.7 without its galaxy. In red light it stayed almost level for some 80 days and then dropped, while the blue-green light faded from the start. That is what a big star does when its core collapses (type II). Three more things agree:

- The survey's master picture of the place was built in those months, and the light is "missing" there ever since (ZTF18acussdv, see [hidden_2018](../hidden_2018/README.md)).
- The Gaia satellite passed on 2 July 2018 and saw a source two magnitudes brighter than on its other visits.
- The dot is {F1['core']}″ from the centre of the galaxy. So a flare of the core is the one other explanation, but the galaxy has the infrared colour of a quiet one.

A supernova this bright is normally reported within days. I found no report of it.

## How they were found

1. I took all slow "variable stars" of the two tables that lie away from the Milky Way, 57,640 in all.
2. A real star is always there. So everything that the Gaia satellite saw again and again at that spot was taken out. {num(C['pool'])} were left that are bright enough and change enough. {num(GL)} of these lie next to a bright star, whose glare and reflections in the camera make false flares, and were left out.
3. The public ZTF light curve, which now runs from March 2018 to 2025, must show **one** flare of 6 to 420 days and otherwise stay flat. {part}
4. Everything within 10″ of a known event was taken out.
5. Known variable stars and active galaxies were taken out too.
6. For the rest I subtracted later ZTF photos from those taken at the flare. There must be one sharp dot.
7. I looked at every picture and every curve.

## Why I think they are supernovae

- **The same search finds the known ones.** {len([i for i in H if R[i]['k']=='single' and R[i]['sn']>=8])} of the flares are already in the lists. {typed} of them have a type: {ty['SN']} are supernovae{X3}.
- **The new light is a point.** In the subtracted photos a sharp dot is left. The same test finds {kg} of {len(K)} known supernovae. In the same galaxies one year after the flare it finds a dot in {eg} of {len(E)}.
- **The survey itself noticed them.** For {S['alerts']} of the {S['n']} ZTF's own system sent out alerts of new light at that very spot during the flare, up to {S['alerts_max']} for one event. The names of these alerts are in the list. As far as I can see nobody reported them to the official register.
- **The galaxies are quiet ones.** {WI[1]} of them have good infrared colours from the WISE satellite. {'None has' if not WI[0] else str(WI[0])+' has'} the colour of an active core.
- **It is usually beside the centre.** For half of them the dot is more than {S['core'][1]}″ from the centre of the galaxy{f" (known ones: {C['kc']}″)" if kc else ''}. A flaring galaxy core would sit exactly on it.
{HB}- **They are as bright as supernovae.** For {S['abs_n']} the distance of the galaxy is known or can be estimated from its colours. The true brightness is {m(S['abs'][1])} in the middle, and half of them lie at {m(S['abs'][0])} to {m(S['abs'][2])}. {('Only '+str(S['spec'])+' of these distances are' if S['spec']>1 else 'Only one of these distances is')+' measured'}, so single values can be well off.{odd}

Most of them went off in the first months of the survey. The archive of public ZTF alerts that I use begins on 4 May 2018. {S['before_may']} of the {S['n']} were brightest before that day and {S['before_july']} before 1 July 2018. That may be why nobody followed them up.

## What is not proven

- As far as I know there is no spectrum of any of them, and now nobody can take one. They stay *probable*.
- {'Close to the centre a flare of the galaxy core, or a star torn apart by its black hole, is also possible. This applies to '+', '.join(S['core_near'][:-1])+' and '+S['core_near'][-1]+'.' if S['core_near'] else 'Close to the centre of a galaxy a flare of the core is also possible.'}
- "Not in the lists" means: Transient Name Server (full public list of 25 December 2026), Open Supernova Catalog, the two public type Ia samples of the ZTF team (4,389 events), the ZTF Bright Transient Survey, the SNAD catalogue, the Catalina survey's lists, MASTER, the CBAT list, all objects with a ZTF name in SIMBAD, and Milliquas for active galaxies. The ZTF team may well have some of them in its own files.
- A few could be an outburst of a faint star of our own galaxy that happens to lie in front of another one.
- The place of a star in the old list is often that of the galaxy. The places here are those of the new dot, good to a few tenths of an arcsecond.

## Who was first

- The star list is the work of [Chen and others 2020](https://arxiv.org/abs/2005.08662). A few wrong entries among 780,000 are normal, and without their list I would not have found these.
- Jiashuo Zhang showed [in July 2025](https://forums.aavso.org/t/some-misclassified-variable-star-entries-in-vsx/2963) that eleven of these "stars" are supernovae that were already known. That the list holds supernovae is therefore not my discovery. What is new here, as far as I know, are the ones that nobody had reported as supernovae.
- The SNAD team found unreported supernovae of 2018 in the public ZTF data with other methods ([Aleo and others 2021](https://arxiv.org/abs/2111.11555)).

If one of these is on a list I did not check, please open an issue. Corrections are made in the open.

## The files

| File | What is in it |
|---|---|
| [list.csv](list.csv) | the {S['n']} events: place, date, brightness, galaxy, the name and period it has as a "star" |
| [light_curves.csv](light_curves.csv) | the public ZTF measurements, 2018 to early 2021 |
| [not_in_the_list.csv](not_in_the_list.csv) | {S['out']} that dropped out, and why |

| Name | Filed as | Place (J2000) | Brightest about | Explosion alone, brightest | From the centre | True brightness |
|---|---|---|---|---|---|---|
"""+'\n'.join(f"| {r['name']} | {r['filed_as']} | {r['ra']} {r['dec']} | {r['brightest_about']} | {r['explosion_alone_mag']} ({r['filter']}) | {r['arcsec_from_galaxy_core'] or ''}{'″' if r['arcsec_from_galaxy_core'] else ''} | {m(r['true_brightness'])} |" for r in L)+"\n\n## All of them\n\n*For each event: the galaxy in colour (25″ wide), the photos of 2018 minus later photos, and the light curve.*\n\n"+'\n\n'.join(f'![Evidence {k+1}](evidence_{k+1}.jpg)' for k in range(S['sheets']))+"""

---

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: ZTF (public data releases, images from IRSA, light curves through the SNAD service), Gaia DR4 (ESA/Gaia/DPAC), Transient Name Server, SIMBAD and VSX (AAVSO; through NASA's HEASARC), Milliquas. Galaxy pictures and distances: Legacy Surveys / D. Lang (Perimeter Institute) and Pan-STARRS1.
"""
open(D+'README.md','w',encoding='utf8',newline='\n').write(t); print(len(t))
