import json,csv,math,pickle
R='../../'; F=json.load(open('sib3.json')); LINK=dict(supernovae='../supernovae/README.md',hidden_2018='../hidden_2018/README.md',never_registered='../never_registered/README.md')
def sx(a,d):
    h=a/15; m=(h%1)*60; s=(m%1)*60; q='-' if d<0 else '+'; d=abs(d); dm=(d%1)*60; ds=(dm%1)*60; return f'{int(h):02d}:{int(m):02d}:{s:05.2f} {q}{int(d):02d}:{int(dm):02d}:{ds:04.1f}'
rows=[]; W=csv.writer(open(R+'siblings/families.csv','w',newline='',encoding='utf8')); W.writerow('our_object,ztf_object,page,ra_deg,dec_deg,brightest_seen,magnitude,galaxy,partner,partner_type,partner_ra_deg,partner_dec_deg,partner_date,partner_mag,separation_arcsec,separation_kpc,years_between,redshift,redshift_from,true_brightness_of_ours'.split(','))
OSCN={'SN2008fj':'SN 2008fj','SN2014O':'SN 2014O','SN2014cu':'SN 2014cu','PTF10jdw':'PTF10jdw'}
def yr(s): p=s[:10].split('-'); return int(p[0])+(int(p[1])-1)/12+(int(p[2]) if len(p)>2 else 15)/365.25
for f in F:
    e=f['e']; new=e['page']=='siblings'; mag='' if e['mag'] in(None,'None') else e['mag']; n=e['n']; nm=n if new else f"[{n}]({LINK[e['page']]})"; ps=[]
    for i,p in enumerate(f['P']):
        pn=OSCN.get(p['n'],p['n']); t=p['type'].replace('SN ','').replace(' P','P'); k=(f.get('kpc') or [None]*9)[i]; ps.append((pn,t,p['date'][:10],p['sep'],k)); W.writerow([n,e['o'],e['page'] if not new else 'new here',e['ra'],e['dec'],e['date'],mag,e['gal'],pn,t,p['ra'],p['dec'],p['date'][:10],p['mag'],p['sep'],k if k else '',round(yr(p['date'])-yr(e['date']),1),f['z'] or '',f['zs'] or '',f.get('M') if f.get('M') is not None else ''])
    ty=any(t for _,t,*_ in ps); rows.append((0 if ty else 1,new,f"| {nm} | {sx(e['ra'],e['dec'])} | {e['date'][:7]} | {mag or '?'} | "+'<br>'.join(f"[{a}](https://www.wis-tns.org/object/{a.split()[1]})"+(f' ({t})' if t else '') if ' ' in a else f'{a} ({t})' for a,t,*_ in ps)+' | '+'<br>'.join(d[:7] for _,_,d,*_ in ps)+' | '+'<br>'.join(f'{s:.0f}″'+(f' ({k*3.26:.0f},000 ly)' if k else '') for *_,s,k in ps)+' |'))
H='| Not registered | Place (J2000) | Seen | Mag. | In the register | Seen | Apart |\n|---|---|---|---|---|---|---|\n'; T1=H+'\n'.join(r[2] for r in rows if not r[0]); T2=H+'\n'.join(r[2] for r in rows if r[0]); n1=sum(not r[0] for r in rows); n2=len(rows)-n1; nn=sum(r[1] for r in rows)
print(len(rows),n1,n2,nn)
open(R+'siblings/README.md','w',encoding='utf8',newline='\n').write(f'''# Two explosions, one galaxy

When a galaxy makes one supernova, it often makes another. I put my lists of unregistered explosions next to the official register (the Transient Name Server) and looked for galaxies that are in both: **{len(rows)} galaxies with a registered explosion have at least one more that nobody registered.** In {n1} of them the registered one has a spectrum that proves it was a supernova.

## UGC 2270: four in eleven and a half years

![UGC 2270](ugc2270.jpg)

*Left: the galaxy (Pan-STARRS1). Yellow: the three registered supernovae. Blue: the fourth, which came first. Right: its light in Gaia's data.*

UGC 2270 (also 2MASX J02483091+5045163) is a spiral in Perseus, about 230 million light-years away. The register has three supernovae in it, all of type II, the death of a massive star: [SN 2021cah](https://www.wis-tns.org/object/2021cah), [SN 2022dbk](https://www.wis-tns.org/object/2022dbk) and [SN 2026amsi](https://www.wis-tns.org/object/2026amsi), found on 3 December 2026. Gaia's fourth data release shows one more light, on the southern edge of the disc: [S79](../supernovae/README.md) at 02:48:30.06 +50:44:47.0, magnitude 18.5 on 29 June 2015 and two magnitudes fainter by October. If it belongs to the galaxy, its true brightness was about −16.4 when Gaia first saw it, normal for a supernova. **That makes four probable supernovae since June 2015.** The Milky Way makes one or two in a hundred years.

One caution: UGC 2270 lies only 8° from the plane of our own Milky Way, so a nova or a dwarf nova in the foreground is not excluded for S79. Nobody took a spectrum.

## All {len(rows)}

![All families](families.jpg)

*Blue circle: ours, not registered. Yellow square: registered. White bar: 10″. Pictures: Legacy Surveys, Pan-STARRS1, DSS2.*

### Partner is a proven supernova ({n1})

{T1}

### Partner is registered, but nobody took its spectrum ({n2})

A light with the name AT is not proven to be a supernova.

{T2}

Everything is in [families.csv](families.csv), also the distances and the true brightness where a redshift is known. The redshift is that of the partner, or a measured one of the galaxy.

- **Three were on none of my lists before.** ZTF22abyotcf (December 2022, magnitude 18.4), ZTF19aavnzpv (June 2019, 19.6) and ZTF23aagwfum (April 2023, 20.0) had not passed my first search. A registered neighbour made me look again. For the last two I measured the light on ZTF's own photos: it is there, less than half an arcsecond from the place of the alerts, and gone some months later. ZTF22abyotcf shows in the full ZTF record as well.
- **S104 has two partners.** VII Zw 285 is a pair of galaxies pulling at each other. S104 went off in the big one in 2015, SN 2020axk (type Ia) and AT 2024dtt in the small one.
- **S43** sits in UGC 4261, two galaxies in collision, 4″ from the type Ia supernova SN 2026bsa.

## Is it chance?

No. Between 2 and 10″ from my explosions the register has another event 13 times. When I shift all places by some arcminutes, I find 0.1. Between 10 and 30″ it is 21 against 3.3. I then looked at a picture of each one and kept those where both lie in the same galaxy, or in two that touch. Three that looked good at first are left out: H211 (the partner lies outside the galaxy), ZTF20aalbfpx (two separate galaxies) and ZTF19abtdulo (its alerts do not hold up on the photos).

This shows that the two share a galaxy. It does not prove that each light was a supernova.

## Both not registered

In two more galaxies neither of the two is in the register: ZTF19abezqvt (July 2019) with ZTF20abqtljr (August 2020), 2.9″ apart at 23:25:09.4 +13:17:27, and ZTF18abdmegb (July 2018) with ZTF22aahmuew (April 2022), 1.4″ apart at 16:40:23.6 +61:32:13. More pairs of that kind, so close that ZTF gave both the same name, are on the page [flared_twice](../flared_twice/README.md).

## Why it matters, and who did this before

Two supernovae in one galaxy lie at the same distance. So they are a good test of how well explosions work as distance markers, and of how often a galaxy makes them. Others have collected such families: [Graham and others 2022](https://arxiv.org/abs/2112.14819) (five galaxies with two each in ZTF's bright survey), [Biswas and others 2021](https://arxiv.org/abs/2103.16978) (two within 200 days, 0.6″ apart), [Kelsey 2023](https://arxiv.org/abs/2303.02020) (158 galaxies with more than one type Ia), [Scolnic and others 2020](https://arxiv.org/abs/2002.00974), [Dhawan and others 2024](https://arxiv.org/abs/2406.01434), [Salo and others 2025](https://arxiv.org/abs/2504.04641). They all start from registered supernovae. Here one of the two was missing from the register, so these pairs could not be on their lists. I did not find any of the {len(rows)} named as a pair elsewhere, but I cannot rule it out.

## What is not proven

- None of the unregistered ones has a spectrum. They are *probable* supernovae, for the reasons on their own pages.
- The magnitude is the brightest one the survey happened to see, not the real peak.
- Same galaxy means: both lie on it in the picture. A chance line-up is possible in single cases.

*Register: state of 26 December 2026. Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
''')
