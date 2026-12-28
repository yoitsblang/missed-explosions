import json,collections,shutil,csv,os,statistics as st
B='F:/Clusters/nova/cls/big/'; P='../../supernovae/'; A=json.load(open(B+'t3table.json')); U=[t for t in A if not t['not_used_because']]; X=[t for t in A if t['not_used_because']]
n=len(U); c=collections.Counter(t['type'] for t in U); els=sum(bool(t['type_named_elsewhere']) for t in U); g=[t for t in U if t['gaia_team_guess']]; new=sum(not t['type_named_elsewhere'] and not t['gaia_team_guess'] for t in U); nog=sum(t['galaxy_redshift_measured']=='' for t in U)
fam=lambda s:'Ia' if 'Ia' in s else 'II' if 'II' in s else ''; cmp=[(t['type'],fam(t['gaia_team_guess'])) for t in g if fam(t['gaia_team_guess']) and t['type']!='Ib/c']; same=sum(a==b for a,b in cmp)
gz=[t for t in U if t['galaxy_redshift_measured']!='']; w1=sum(abs(t['galaxy_redshift_measured']-t['redshift_from_supernova'])<=.01 for t in gz); md={k:st.median(t['true_brightness'] for t in U if t['type']==k) for k in c}
rep=collections.Counter(t['reported_by'].replace(' and others','') for t in U); print(n,c,els,len(g),new,nog,len(cmp),same,len(gz),w1,md,rep.most_common(12)); json.dump(dict(n=n,Ia=c['Ia'],II=c['II'],Ibc=c['Ib/c'],new=new,nog=nog,els=els,guess=len(g)),open(B+'page3.json','w'))
why=collections.Counter(t['not_used_because'] for t in X); print(why)
def row(t):
    d='; '.join(x for x in(t['doubt'],('type known: '+t['type_named_elsewhere']) if t['type_named_elsewhere'] else '',('Gaia team at the time: '+t['gaia_team_guess']) if t['gaia_team_guess'] else '') if x)
    return f"| {t['name']} | {t['found']} | {t['type']} | {t['redshift_from_supernova']:.3f} | {t['galaxy_redshift_measured'] if t['galaxy_redshift_measured']!='' else '-'} | {t['million_light_years']} | {str(t['galaxy']).replace('- G ','-') or '-'} | {t['reported_by']} | {d} |"
M=f"""# {n} explosions that had no official type

![Twelve of them in their galaxies](register_types.jpg)

*Twelve of the {n}. The circle marks the place of the explosion. Photos: DESI Legacy Imaging Surveys.*

Written 28 December 2026. The world's register of new lights in the sky (the [Transient Name Server](https://www.wis-tns.org)) holds many thousands of explosions that somebody found, but that never got an official type. There was no telescope time to take a proper spectrum, and now they are gone.

But the Gaia satellite had looked at many of them while they shone, and each time it took a very coarse spectrum. Those came out this month. So I ran the [same frozen program](types.md) on 1,061 such entries of 2014 to 2019, one time.

**Result: {n} of them get a type: {c['Ia']} type Ia, {c['II']} type II, {c['Ib/c']} type Ib or Ic.** For most of the others the light is too weak, or two types fit equally well.

**I did not discover any of these explosions.** The people who did stand in the list. What is new here is what kind of explosion it was and how far away.

## Does it hold up?

![Distances and true brightness](register_types.png)

**1. The galaxies agree.** The program does not know which galaxy an explosion is in. For 121 of its answers other astronomers have measured the distance of the galaxy. **119 of the 121 agree** (redshift within 0.02, the limit I had set before; I needed 90%). When I shuffle the galaxies, not one of 10,000 tries comes close (best: 98 of 121).

**2. The brightness fits the type.** The program only looks at the shape of the spectrum, never at how bright it is. Yet its type Ia come out about 5 times as bright as its type II, as they should (absolute magnitude {md['Ia']:.1f} against {md['II']:.1f}).

**3. Others agree, mostly.** For 24 answers I found a type somewhere else afterwards, mainly in the [Open Supernova Catalog](https://github.com/astrocatalogs/supernovae). 22 of the 24 fit (92%, I needed 90%, so this was close). One is plainly wrong: **2016N is a type II, my program says Ib or Ic.** The other, 2016dpd, has two different types in the catalog itself.

**4. The Gaia team's own guesses agree.** At the time, the Gaia alerts team ran a quick program of its own on these spectra (GS-TEC, [Blagorodnova and others 2014](https://ui.adsabs.harvard.edu/abs/2014MNRAS.442..327B/abstract)) and wrote the guess into the comment on [their alerts page](https://gsaweb.ast.cam.ac.uk/alerts/alertsindex). I found that only after my run. {len(g)} of the {n} have such a guess. Where both say Ia or II, {same} of {len(cmp)} are the same. **So for these {len(g)} the Gaia team was first with an idea of the type.**

## What went wrong

- **Six answers were impossible, and only a check I had not planned caught them.** At the distance the program gave, they would be brighter than any normal supernova. The brightest, 2017chp, is probably a flaring star in our own galaxy, as the Gaia team had already suspected. They are taken out.
- One more (2017fzo) was on a list of possible flaring stars and has no galaxy. Taken out.
- Three type Ia look too faint for their type (2018gfd, 2019cch, 2016ggt). They stay in the list with a mark.
- {why['core']} answers lie within 1.5 arcseconds of a galaxy's centre, where an [earlier test](types.md) showed that the program can be fooled. {why['too near']} have a redshift below 0.004, three of them are known novae. In {why['galaxy disagrees']} the galaxy disagrees. All left out, by rules I had written before the run.

All {len(X)} that I took out are at the end of the [table](register_types.csv), each with the reason.

## What is new, and what is not

- {els} of the {n} already had a type somewhere, though not in the register. 2016jbu even has several papers ([Kilpatrick and others 2018](https://ui.adsabs.harvard.edu/abs/2018MNRAS.473.4805K/abstract), [Brennan and others 2022](https://arxiv.org/abs/2102.09572)).
- {len(g)} have the Gaia team's quick guess.
- **For the other {new} I found no type anywhere.** I looked in the register, the Open Supernova Catalog, the Gaia alerts page, the ZTF Bright Transient Survey and David Bishop's [supernova list](https://www.rochesterastronomy.org/supernova.html). I could not search every paper.
- **For {nog} of them no measured distance of a galaxy is in NED.** The explosion itself now gives one, good to about 0.006 in redshift.

## What it cannot do

- In the exam about 3 in 100 types were wrong. Type Ib or Ic is the weak spot: take those {c['Ib/c']} with care.
- It cannot tell the finer kinds (IIn, IIP, 91bg and so on).
- The spectra are coarse. For one single object a real spectrum of its galaxy is better than all of this.

## Who found them

""" + ', '.join(f"{k} ({v})" for k,v in rep.most_common(12))+f""" and others. The name is the first one in the register's list of reporters; the surveys behind them are mostly Gaia, ATLAS, ASAS-SN, Pan-STARRS and MASTER.

The rules, the program and all checks: [code_types](code_types) (T3_rules.md). More columns: [register_types.csv](register_types.csv). Spectra: ESA/Gaia/DPAC, Gaia DR4. Galaxy distances: NED. Dust: Schlafly and Finkbeiner 2011 through IRSA.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

## The list

Distance in million light-years, from the measured galaxy where there is one, otherwise from the explosion itself.

| Name | Found | Type | Redshift from the explosion | Galaxy, measured | Million light-years | Galaxy | Reported by | Notes |
|---|---|---|---|---|---|---|---|---|
"""+'\n'.join(row(t) for t in U)+'\n'
open(P+'register_types.md','w',encoding='utf8',newline='\n').write(M)
shutil.copy(B+'register_types.png',P); shutil.copy(B+'register_types.jpg',P)
C=P+'code_types/'
for f in('run3.py','check3.py','check4.py','roch.py','absm.py','mkt3.py','page3.py','fig3.py'): open(C+'t3_'+f,'w',encoding='utf8',newline='\n').write(open(B+f,encoding='utf8').read().replace('C:/Users/'+'HP-'+'Omen/Documents/Sky Hunt/missed-explosions/','../../'))
shutil.copy('F:/Clusters/nova/cls/T3_rules.md',C)
