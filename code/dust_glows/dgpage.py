import csv,json
R='../../'
L=list(csv.DictReader(open('dg_out/flashes.csv',encoding='utf8'))); H=list(L[0])
F=[l.rstrip('\n').split('\t') for l in open('../lit/vz/flaires.tsv',encoding='utf8') if not l.startswith('#') and l.strip()]; D={d['Name'].split()[-1]:d for d in (dict(zip(F[0],x)) for x in F[3:])}
for r in L:
    e=D[r['name']]['e_z'].strip(); r['redshift']=r['redshift'].strip(); r['redshift_kind']='' if not r['redshift'] else 'measured' if e and float(e)==0 else 'estimated from colours' if e else 'see Flaires'
    if r['name'].startswith('J065257'): r['redshift'],r['redshift_kind']='0.1515','measured (DESI DR1)'
H.insert(5,'redshift_kind'); w=csv.DictWriter(open(R+'flashes.csv','w',newline='',encoding='utf8'),H); w.writeheader(); w.writerows(L)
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
- **What is new here:** another telescope, later years (the glows I found flashes for began between late 2017 and 2021, plus a few later ones) and more galaxies. One clean flash is on both lists, J153653.09+315115.6. For the unreported glows I get 65 of 255, one in four, which fits their number.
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

## What they are

I can't tell for each one. A star torn apart by a giant black hole does this. So does a sleepy black hole that starts to feed. A supernova in a dusty centre can do it as well, but it rarely makes a glow this strong and long. If the estimated distances are right, the flashes had true brightnesses between about −17.5 and −22, which covers all three.

The other 29 unregistered ones are in the csv file: 15 weak cases, where the flash rests on few or noisy measurements, and 14 galaxies whose cores look active all the time.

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
