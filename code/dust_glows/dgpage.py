import csv,json
R='../../'
L=list(csv.DictReader(open('dg_out/flashes.csv',encoding='utf8'))); H=list(L[0])
F=[l.rstrip('\n').split('\t') for l in open('../lit/vz/flaires.tsv',encoding='utf8') if not l.startswith('#') and l.strip()]; D={d['Name'].split()[-1]:d for d in (dict(zip(F[0],x)) for x in F[3:])}
for r in L:
    e=D[r['name']]['e_z'].strip(); r['redshift']=r['redshift'].strip(); r['redshift_kind']='' if not r['redshift'] else 'measured' if e and float(e)==0 else 'estimated from colours' if e else 'see Flaires'
    if r['name'].startswith('J065257'): r['redshift'],r['redshift_kind']='0.1515','measured (DESI DR1)'
K=json.load(open('ir/col2.json'))
for r in L:
    k=(K.get(r['name']) or {}).get('late'); r['green_to_red_later']=k[0] if k and r['group']!='active core' else ''; r['green_to_red_later_error']=k[1] if k and r['group']!='active core' else ''
v=[(r['green_to_red_later'],r['name']) for r in L if r['group']=='clean' and r['green_to_red_later']!='']; nb=sum(x>=.8 for x,_ in v); nr=sum(x<.6 for x,_ in v); print('late colour',len(v),'blue',nb,'red',nr); assert (len(v),nb,nr)==(33,24,6)
tc=[x for r in json.load(open('ir/class.json')) if r['cls']=='T' for x in r['tns'][:1]]; print('classes',[x[:2] for r in json.load(open('ir/class.json')) if r['cls']=='T' for x in r['tns'] if x[1]])
H.insert(5,'redshift_kind'); H+=['green_to_red_later','green_to_red_later_error']; w=csv.DictWriter(open(R+'flashes.csv','w',newline='',encoding='utf8'),H); w.writeheader(); w.writerows(L)
T=[]
for r in sorted([r for r in L if r['group']=='clean'],key=lambda r:r['name']):
    k=[]; al=r['ztf_alert_names'].split()
    if r['majumdar_2026']: k.append('flash: Majumdar+ 2026')
    if r['van_velzen_2024']: k.append('flash: van Velzen+ 2024')
    if r['anilkumar_2026']: k.append('flash: Anilkumar+ 2026')
    if r['name'][:5] in('J1031','J1415'): k.append('listed as a possible quasar')
    if r['name'][:5]=='J1027': k.append('listed as an active core')
    z=r['redshift']; z=(z if 'meas' in r['redshift_kind'] else '~%.2f'%float(z)) if z else '?'
    T.append(f"| {r['name']}{' ('+al[0]+')' if al else ''} | {float(r['ra_deg']):.5f} {float(r['dec_deg']):+.5f} | {z} | {r['flash_brightest']} | {r['flash_magnitude']} | {r['infrared_glow_began']} | {('×'+r['infrared_3.4um_times_normal']) if r['infrared_3.4um_times_normal'] else '?'} | {'; '.join(k) or '**nothing found**'} |")
print(sum('nothing' in t for t in T),len(T)); wk=[r['name'] for r in L if r['group']=='weak']; ac=[r['name'] for r in L if r['group']=='active core']; print(len(wk),len(ac))
S='''# The flashes behind the dust glows

When something very bright flares up in the middle of a galaxy, its light warms the dust around it. The dust then glows in infrared light, for years. It is an echo of the flash. Infrared satellites have seen hundreds of such glows, but for most of them nobody ever reported the flash itself. Was it hidden behind the dust, or did it just go unnoticed?

I checked 297 of these glows, from about 2018 on, in the public light curves of the Zwicky Transient Facility (ZTF), a survey telescope in California. **In 101 of them, one in three, the galaxy did flash in visible light. 65 of these flashes are not in the official register.** Thirty-six of the 65 are clean cases, shown below, and for 26 of those I found no earlier report of the flash at all.

## Who was first

- The **glows** are not mine. They come from the catalogue *Flaires* by [Necker and others 2025](https://doi.org/10.1051/0004-6361/202451340), 823 infrared flares found with the NEOWISE satellite.
- The **question** is not mine either. On 7 December 2026 [Majumdar, Wyrzykowski and Gromadzki](https://arxiv.org/abs/2612.10806) published "Optically dark or optically missed?". They used the new Gaia data, which run from 2014 to early 2020, and found flashes for 19 of 87 glows that had none on record. That is about one in five, and they say it is a lower limit. I had not seen their paper when I did this search. Theirs has better positions, colours and even spectra.
- **What is new here:** another telescope, later years (the glows with a flash began between late 2017 and mid-2021) and more galaxies. One clean flash is on both lists, J153653.09+315115.6. For the unreported glows I get 65 of 255, one in four, which fits their number.
- Some flashes were in tables of ZTF flares before, without the glow or without a class: [van Velzen and others 2024](https://arxiv.org/abs/2111.09391) and [Anilkumar and others 2026](https://arxiv.org/abs/2607.28510). The table says which.

## Do the flashes belong to the glows?

![Timing](timing.jpg)

My search did not know when each glow began. It took any flash between 2018 and 2025. Still, 64 of the 101 flashes were brightest within half a year of the start of the glow. If the two had nothing to do with each other, 29 would be expected, and in 20,000 random shuffles it was never more than 48. (NEOWISE looked only twice a year, so the start of a glow is known to about half a year.)

Two more tests:

- **Ordinary galaxies.** The same search on 418 quiet galaxies without a glow gave 3 flashes, less than one in a hundred.
- **Known ones.** Of 42 glows whose galaxy has an entry in the register, the search found a flash in 36.

It does miss things. Four of the flashes in the Gaia paper belong to glows I tested, and my search caught only one of those four. So one in three is a lower limit too.

## The 36 clean ones

![Light curves 1](flashes_1.jpg)

![Light curves 2](flashes_2.jpg)

*Upper half of each panel: extra visible light, green and red (ZTF). Lower half: extra infrared light at 3.4 (orange) and 4.6 (purple) micrometres (NEOWISE, until August 2024). Dotted line: start of the glow in the Flaires catalogue.*

| Galaxy (ZTF alert name) | Place (J2000, degrees) | Redshift | Flash brightest | Magnitude of the flash | Glow began | Infrared 3.4 µm | Known before |
|---|---|---|---|---|---|---|---|
'''+'\n'.join(T)+'''

"~" means that the redshift is only estimated from the colours of the galaxy. "Glow began" is the first NEOWISE visit that saw it. "Infrared" is the highest level compared with the normal one. "Flash brightest" is what ZTF saw. Where the flash was already fading when ZTF started in spring 2018, the true peak was earlier.

**Worth a second look**

- **J081016.72+490819.5**: bright (magnitude 19.6), quiet before, fades smoothly over a year, in a galaxy with the infrared colour of a normal, quiet one.
- **J231703.06+261401.2**: the strongest glow in the set, almost six times the normal infrared light. The flash took more than three years to fade.
- **J122651.90+403710.3**: the infrared light rose almost tenfold, and since 2022 it has been climbing a little again.
- **J104820.88+282106.6**: slow rise, slow fall, the same in green and red.
- **J065257.81+564141.7** flared twice and glowed twice. It has [its own page](../flared_twice/README.md).

## Six glows that nobody has listed

The Flaires catalogue uses infrared data until early 2022. NEOWISE went on until August 2024. So I also looked the other way round: I took about 4,800 flares at galaxy centres that ZTF had seen, and checked whether the dust glowed afterwards. Besides many flickering cores this gave six flares with a glow that began in 2022 or 2023. None of them is in the register, and I found the glow on no list. Two of the galaxies, ZTF22acaigpl and ZTF22aaylobi, are in the table of active cores of Anilkumar and others.

![Late glows](late_glows.jpg)

| ZTF name | Place (J2000, degrees) | Redshift | Flash | Colour (green/red) | Infrared at 3.4 and 4.6 µm | Note |
|---|---|---|---|---|---|---|
| **ZTF23aabljkg** | 227.67222 +4.90731 | ~0.22 | spring 2023, magnitude 20.1 | 1.0 to 1.3 for more than a year | ×1.5 and ×1.9 | infrared colour of a quiet galaxy; a smaller second hump in 2024, a little light left in 2025 |
| **ZTF23abkgkae** | 119.42786 +51.33364 | ~0.5 | slow, late 2023, magnitude 20.6 | 1.1 to 1.3 | ×1.6 and ×1.5, still rising in March 2024 | gone in 2025 |
| ZTF23aacuzmi | 275.29144 +45.05924 | ~0.28 | January 2023, magnitude 20.0, and again in early 2024 | 0.9 to 1.0 | ×2.0 and ×2.0 | infrared colour of a weak active core; now a little fainter than before the flare |
| ZTF23aaxsejp | 355.21724 +14.04125 | ~0.24 | second half of 2023, magnitude 20.4 | 0.9 to 1.1 | ×1.6 and ×1.6, still rising | infrared colour of an active core |
| ZTF22acaigpl | 212.30310 +38.07065 | ~0.23 | early 2023, magnitude 19.4 | 0.8 to 0.9 | ×2.2 and ×2.7 | the infrared was already restless from 2019 on |
| ZTF22aaylobi | 259.10668 +26.34232 | ~0.29 | late 2022, magnitude 19.7 | 0.6, later 0.4 | ×1.7 and ×1.6 | red: a supernova, or much dust |

The first two are the best cases for a torn star.

## Most of them stayed blue

An ordinary supernova turns red fast. A month after its peak a type Ia gives only about a third as much green light as red light. I measured the colour of the clean flashes between 25 and 320 days after their brightest point, with the dust of our own galaxy taken out. That worked for 33 of the 36. **24 of the 33 were still blue** (at least 0.8 times as much green as red light), three were in between, and six were red. So most of these are not ordinary supernovae. The numbers are in the csv file.

Red ones are not out of the race. Dust in the galaxy itself makes any flash look redder, and these galaxies have dust, or there would be no glow.

## What they are

I can't tell for each one. A star torn apart by a giant black hole makes a blue flash that stays blue, and a glow. So does a sleepy black hole that starts to feed. And some rare kinds of supernova do it too. The registered flashes that my search found again are a warning here. Only seven of the 36 have a known class: one torn star, two active cores and **four supernovae**, of rare kinds that shine on their gas for a long time or are extremely bright (two SLSN-II, one IIn, one IIL). If the estimated distances are right, the flashes had true brightnesses between about −17.5 and −22, which covers all three.

The other 29 unregistered ones of the 65 are in the csv file: 15 weak cases, where the flash rests on few or noisy measurements, and 14 galaxies whose cores look active all the time.

## What is not proven

- The light curves used here measure the whole galaxy, so they don't show where in it the flash was. I measured three of the 36 on the original ZTF photos (J105515, J122651 and J162343). There the flash is real and lies within half an arcsecond of the centre.
- None of these flashes has a spectrum from the time it shone, as far as I know.
- "Nothing found" means: not in the Transient Name Server within 3″, not in the papers named above, and no paper found in a web and arXiv search (26 December 2026). Many of these galaxies did send ZTF alerts, whose names are given. Nobody seems to have followed them up.
- I sorted the flashes into clean, weak and active by eye.

If you know of an earlier report, please open an issue and I will credit it.

---

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*

Data: ZTF public data releases (SNAD light curve service and IRSA), NEOWISE, Flaires (Necker and others 2025, through VizieR), ALeRCE broker, Transient Name Server, Milliquas, DESI DR1.
'''
open(R+'README.md','w',encoding='utf8',newline='\n').write(S)
