import json,glob,csv,collections,numpy as np; import zj
P='REPO/quasar_distances/'; F=json.load(open('final.json')); w=F['wrong']; l=lambda a,b:abs(np.log((1+a)/(1+b)))
def ly(q): x=np.linspace(0,q,3000); return 13.97*np.trapezoid(1/((1+x)*np.sqrt(.3*(1+x)**3+.7)),x)
A=[r for r in json.load(open('res.json')) if r['set']=='A']; Ao=[r for r in A if r['ok']]; ca=[r for r in Ao if abs(r['d'])>.03]; nA=len(A); nAo=len(Ao)
SRC={'0530':'Drinkwater 1987, thesis','0897':'Iovino, Clowes, Shaver 1996','1616':'Savage, Bolton 1979','1621':'Savage and others 1984','1622':'Savage and others 1985','1231':'Calán-Tololo survey, Maza and others 1994','0686':'Goldschmidt and others 1999 (Edinburgh)','0800':'Hazard, unpublished list','0087':'Arp 1984','0082':'Arp, Surdej 1982','1477':'Popescu and others 1996','0829':'Hewitt, Burbidge 1993','1299':'Monk and others 1988','0917':'Jauncey and others 1978','2038':'Wilkes and others 1994','0221':'Borra and others 1989','2014':'Wei and others 1997','0465':'Darling, Wegner 1996','0346':'Chen 1984','0704':'Graham and others 2014','0018':'Afanasjev and others 1979','0442':'Cristiani and others 1995','0824':'Hewett and others 1995 (LBQS)','2011':'Wegner, Boley 1993','2004':'Weedman 1985','2108':'Wright and others 1977','0804':'Healey and others 2008','0446':'Croom and others 2001','0883':'Huo and others 2013','1135':'Maddox and others 2012','6dF':'6dF Galaxy Survey','2QZ':'2QZ and 6QZ surveys','AT20G':'AT20G radio survey','UVQS':'UVQS survey','PRFhiz':'QUBRICS, colours only'}
try: SRC.update({k:v for k,v in json.load(open('src.json')).items() if k not in SRC and not k.startswith('LAM')})
except FileNotFoundError: pass
src=lambda c:SRC.get(c,'LAMOST survey' if c.startswith('LAM') else c)
sp=[r for r in w if r['sdss20'] and l(r['sdss20'],r['za'])<.03]; nd=[(r,a) for r in w for a in r['ned'] if l(a[0],r['za'])<.03]; dif=[l(r['sdss20'],r['za']) for r in sp]+[l(a[0],r['za']) for r,a in nd]; new=[r for r in w if not r['known']]; old=[r for r in new if any(l(a[0],r['zp'])<.03 for a in r['ned'])]; none=[r for r in new if not r['ned']]
RU=[r for f in glob.glob('race_r_*.json') for r in json.load(open(f))]; g=lambda t:[r for f in glob.glob(f'race_{t}_*.json') for r in json.load(open(f))]; c1,c2=g('cal'),g('c'); v1,v2=[[a[1]-r['p'] for r in c for a in r['alt']] for c in(c1,c2)]
WA=[r for r in w if r['cls']=='A']; WB=[r for r in w if r['cls']=='B']; mod=lambda r:[v for v in(r['sdss20'],r['desi']) if v]; new=[r for r in WA if not r['known']]; old=[r for r in new if any(l(a[0],r['zp'])<.03 for a in r['ned'])]; none=[r for r in new if not r['ned']]
sp=[r for r in w if mod(r)]; ok=[r for r in sp if any(l(v,r['za'])<.03 for v in mod(r))]; dif=[min(l(v,r['za']) for v in mod(r)) for r in ok]; op=[r for r in F['open'] if mod(r)]; opw=[r for r in op if not any(l(v,r['zp'])<.03 for v in mod(r))]
json.dump(dict(proven=len(WA),likely=len(WB),new=len(new),ned_old=len(old),ned_none=len(none),spec=len(sp),spec_ok=len(ok),med=float(np.median(dif)),A=nA,Ao=nAo,open=len(F['open']),right=len(F['right']),open_wrong=len(opw)),open('num.json','w'))
f4=lambda v:'' if not v else '%.4f'%v
rows=[dict(name=r['name'],ra='%.5f'%r['ra'],dec='%.5f'%r['dec'],G='%.2f'%r['G'],z_published=r['zp'],published_by=src(r['rz']),z_new='%.3f'%r['za'],certainty={'A':'proven','B':'likely'}[r['cls']],hydrogen_sigma_at_new_place='' if r['ha_new'] is None else r['ha_new'],hydrogen_sigma_at_old_place='' if r['ha_old'] is None else r['ha_old'],race_W='%.0f'%r['W'],free_search='passes' if r['free'] else '',z_rough_gaia_quaia='%.3f'%r['zq'],light_years_old_billion='%.1f'%ly(r['zp']),light_years_new_billion='%.1f'%ly(r['za']),z_SDSS_DR20=f4(r['sdss20']),z_DESI_DR1=f4(r['desi']),z_NED=' / '.join('%.4f (%s)'%(a[0],a[1]) for a in r['ned']),right_value_known_before_from=r['known'].replace('!','')) for r in sorted(w,key=lambda r:r['ra'])]
def wr(n,R):
    with open(P+n,'w',encoding='utf8',newline='') as f: c=csv.DictWriter(f,R[0].keys()); c.writeheader(); c.writerows(R)
wr('corrected_quasars.csv',rows)
wr('fair_sample.csv',[dict(name=r['name'],ra='%.5f'%r['ra'],dec='%.5f'%r['dec'],G='%.2f'%r['G'],z_published=r['zp'],z_spherex='%.3f'%r['z'],gain='%.0f'%r['gain'],lead='%.0f'%r['lead'],clear_answer='yes' if r['ok'] else '') for r in sorted(A,key=lambda r:r['zp'])])
wr('other_suspects.csv',[dict(name=r['name'],ra='%.5f'%r['ra'],dec='%.5f'%r['dec'],G='%.2f'%r['G'],z_published=r['zp'],published_by=src(r['rz']),z_rough_gaia_quaia='%.3f'%r['zq'],race_W='%.0f'%r['W'],answer={'right':'published value is right','open':'SPHEREx has no answer'}[k],z_SDSS_DR20=f4(r['sdss20']),z_DESI_DR1=f4(r['desi'])) for k in('right','open') for r in F[k]])
tot=collections.Counter(src(j['rz']) for f in('join.json','join2.json') for j in json.load(open(f))); dc=collections.Counter(src(r['rz']) for k in('wrong','right') for r in F[k]); wc=collections.Counter(src(r['rz']) for r in WA)
big=sorted(new,key=lambda r:-abs(ly(r['za'])-ly(r['zp'])))[:12]
T='\n'.join(f"| {r['name']} | {r['zp']} | **{r['za']:.2f}** | {ly(r['zp']):.1f} | **{ly(r['za']):.1f}** | {src(r['rz'])} |" for r in big)
S='\n'.join(f"| {s} | {tot[s]} | {dc[s]} | **{wc[s]}** |" for s,_ in wc.most_common(10))
hn,ho=[np.median([r[k] for r in WA if r[k] is not None]) for k in('ha_new','ha_old')]
M=f"""# {len(WA)} quasars whose published distance is wrong

Quasars are the brightest lasting lights in the universe: giant black holes swallowing gas. Their distance is read from the colours in their light. Every gas has its own colours, and the farther away a quasar is, the more the growing universe has stretched them toward red. But if one line is mistaken for another, the quasar lands billions of light-years away from its true place, and the mistake is copied from list to list for decades.

NASA's space telescope SPHEREx has photographed the whole sky in 102 infrared colours. In them I can see the strongest line of hydrogen in nearly every bright quasar. That is a second, independent reading, so I used it to check the lists.

**Result: {len(WA)} quasars in the Milliquas catalogue have a wrong distance, and {len(WB)} more probably do. For {len(new)} of the {len(WA)} I found the right distance from a real spectrum nowhere. For {len(old)} of those, NASA's database NED still gives the wrong value (28 December 2026).**

![The same rows in two orders](two_orders.jpg)

*Both pictures are made of the same {len(WA)} rows, one row for each quasar. Only the order is different. On the left they are sorted by the published distance, and the hydrogen light (orange) is scattered. On the right they are sorted by the new distance, and it falls into one line. The fainter blue lines beside it are other gases: hydrogen again, helium and magnesium. They fall into line too. No row was shifted or changed.*

## The biggest jumps

| Quasar | Published redshift | New | Light travelled, old (billion years) | New | Source of the old value |
|---|---|---|---|---|---|
{T}

All of them are in [corrected_quasars.csv](corrected_quasars.csv).

![Five examples](examples.jpg)

*Five examples. Blue: the light in SPHEREx. Grey dashes: where the lines should be if the published distance were right. Orange: where they should be at the new distance.*

## First the good news: the big lists are mostly right

I took {nA} bright quasars by chance, evenly spread in distance. SPHEREx gave a clear answer for {nAo}. **In all {nAo} the catalogue is right.** Two of them looked wrong at first, but both were mistakes of my program (one glitch at the edge of a detector, one single bad point). So a wrong distance is rare among bright quasars.

The wrong ones sit in a few old lists. I found the suspects by comparing the catalogue with rough distances that others had worked out from the colours seen by the Gaia and WISE satellites (the Quaia catalogue). Then SPHEREx decided.

| Source of the published value | Its quasars in this check | Suspects decided by SPHEREx | Proven wrong |
|---|---|---|---|
{S}

In the 1970s to 1990s many quasars were found with a thin glass prism in front of a wide telescope. It draws every star on a photographic plate as a tiny rainbow, thousands at once. The authors knew that these distances were estimates, and some called their quasars candidates. Most of the good ones were measured again later and left these lists. What remained was rarely looked at again.

## How sure is this?

- **The rules came first.** Method and limits were written down before the suspects were measured. Every later change is in [the log](code/RULES.md), with its time and reason.
- **Healthy quasars.** {len(c1)} bright and {len(c2)} faint quasars with a good distance had to compete against ten wrong distances each. A wrong one passed my limit in {sum(x>27.4 for x in v1)+sum(x>27.4 for x in v2)} of {len(v1)+len(v2):,} cases.
- **Real spectra.** After my test was finished I asked the two big modern surveys, Sloan (Data Release 20) and DESI (Data Release 1). They have a spectrum of {len(sp)} of the {len(w)}. **{len(ok)} of {len(sp)} agree with my new distance**, typically to {100*np.median(dif):.1f} percent. The odd one is WEE 34, where all three values differ.
- **Without the hint.** I also searched all distances freely, without using Gaia's rough value at all. {sum(r['free'] for r in w)} of the quasars are found this way too.
- **Hydrogen at the right place.** At the new distances the hydrogen line stands out with a typical strength of {hn:.0f} sigma. At the published distances there is nothing ({ho:.1f} sigma).
- **A list made by somebody else.** Ruturaj Bhosale found wrong distances in the 6dF survey a few days earlier, from other data. I ran {len(RU)} of those through my test: all {sum(r['W']>0 for r in RU)} prefer the corrected distance, {sum(r['W']>27.4 for r in RU)} of them clearly.
- **By eye.** I looked at every one of the {len(w)} spectra.

"Proven" means: the new distance clearly beats the published one, and the hydrogen line is seen at the new place or a modern spectrum confirms it. "Likely" means only the first. I made this split at the end; it can only move names from proven to likely.

## Who knew it before

- **Gaia and Quaia** (Storey-Fisher and others 2024) had roughly the right distance for nearly all of them. That is how the suspects were chosen. New here is the proof with another telescope and another kind of light, and a more exact number.
- **Sloan and DESI** have spectra with the right value for {len(ok)} of them, NED has newer values for a few more. They are marked in the table.
- **Ruturaj Bhosale** ([Skydex 3329](https://github.com/macrogrants/skydex/pull/3329), 24 December 2026) was first with the wrong values in the 6dF survey, among them the radio quasars PKS 0150-334 and PKS 2256-388.
- I found no other check of published quasar distances with SPHEREx (arXiv, Zenodo, Skydex, 28 December 2026).

## The universe is growing, in one picture

![410 quasars](expansion.jpg)

*The healthy quasars from the fair sample, sorted by their published distance. The orange line is always the same colour of hydrogen when it starts its journey. The farther the quasar, the redder it arrives.*

## What this does not say

- {len(F['open'])} suspects stay open, because SPHEREx does not see their lines well enough. For {len(opw)} of these, Sloan or DESI already has a spectrum that speaks against the published value. For {len(F['right'])} suspects the published value is the right one and the rough one was wrong. Both groups are in [other_suspects.csv](other_suspects.csv).
- The new values are good to about one percent. For exact work a normal spectrum is still needed.
- "Distance" here means the redshift. The billions of years follow from it with the usual model of the universe (H0 = 70, 30 percent matter).
- The published values are those of Milliquas version 8 in VizieR. A newer private version may have changed some.

## Files

- [corrected_quasars.csv](corrected_quasars.csv), [fair_sample.csv](fair_sample.csv), [other_suspects.csv](other_suspects.csv)
- [code](code/): the programs, and [the rules and the log](code/RULES.md)

## Data and thanks

SPHEREx (NASA, Caltech, IPAC). Milliquas v8 (Flesch 2023). Quaia (Storey-Fisher and others 2024), made from Gaia (ESA) and WISE (NASA). NED (NASA, Caltech). Sloan Digital Sky Survey DR20. DESI Data Release 1, through the Legacy Surveys viewer. VizieR (CDS, Strasbourg, and its South African mirror).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
"""
open(P+'README.md','w',encoding='utf8',newline='\n').write(M); print(json.load(open('num.json')))
