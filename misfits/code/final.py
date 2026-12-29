# everything together: readings + key + infrared test + Gaia -> table for the page and the counts
import json,csv,collections,math,os,sys
R=json.load(open('rows.json'))+[r for r in json.load(open('rows2.json'))]; G=json.load(open('gaiaq.json')); T={v['n']:v for v in json.load(open('irtest.json')).values()}; I=json.load(open('info.json'))
same=lambda a,b,t=.02:a is not None and b is not None and abs(math.log((1+a)/(1+b)))<t
MISS={1:(None,'my reading was wrong: an ordinary galaxy at 0.141, DESI is right'),71:(2.441,'my reading 2.55 was wrong, Sloan is right'),376:(2.611,'my reading was wrong, Sloan is right'),424:(.136,'my reading was wrong, Sloan is right'),305:(1.10,'my reading 1.22 was wrong, Milliquas is right (infrared)'),250:(2.25,'my reading 1.52 was wrong: a red dwarf star with a quasar at 2.25 beside or behind it'),60:(0.,'my reading 1.51 was wrong: a red dwarf star'),131:(3.09,'my reading 1.606 was wrong; corrected after the infrared light'),108:(3.147,'my reading 1.78 was wrong; corrected after the infrared light (H-alpha 17 sigma)'),106:(2.498,'my reading 3.27 was wrong; corrected after the infrared light (hydrogen 9.8 sigma)'),37:(2.11,'my reading 1.94 was wrong, that is gas in front; corrected after the infrared light (hydrogen 8.8 sigma)'),654:(2.387,'my reading 2.05 was wrong, that is gas in front; corrected after the infrared light (hydrogen 6.6 sigma)'),444:(2.587,'my reading 2.40 was wrong; corrected after the infrared light (hydrogen 7.8 sigma)'),73:(3.25,'my reading 0.88 was wrong; corrected after the infrared light (hydrogen 3.9 sigma and the edge of Lyman alpha)'),137:(1.657,'my reading 1.57 was 3 percent off; corrected after the infrared light (hydrogen 6.0 sigma)')}
MISS[424]=(1.704,'my reading was 1.65; I had wrongly changed it to the 0.136 of Sloan; the infrared light shows hydrogen at 1.70 (6.8 sigma)')
GR={108:'s',106:'s',137:'s',37:'p',654:'p',444:'p',73:'p',424:'p'}; IRFIX=(131,305,108,106,37,654,444,73,137)
def gz(n):
    t=(G.get(str(n)) or {}).get('I/356/qsocand')
    if not t or not t[1]: return None
    v=dict(zip(t[0],t[1][0]))['z'].strip(); return float(v) if v else None
def nm(d):
    h=d['ra']/15; m=(h%1)*60; s=(m%1)*60; a=abs(d['dec']); dm=(a%1)*60; ds=(dm%1)*60; return f"J{int(h):02d}{int(m):02d}{int(s*100)/100:05.2f}{'-' if d['dec']<0 else '+'}{int(a):02d}{int(dm):02d}{int(ds*10)/10:04.1f}"
out=[]; c=collections.Counter()
for r in R:
    n,z,s=r['n'],r['z'],r['s']; note=''; miss=n in MISS
    if s not in 'sp' or z is None: c['no answer or only a limit']+=1; continue
    if miss: c['misses']+=n!=424; c['corrected by infrared']+=n in IRFIX; note=MISS[n][1]; z=MISS[n][0]; s=GR.get(n,s)
    if r['desi_ok'] or (miss and z is None): c['DESI right']+=1; continue
    if z<.02: c['stars']+=1; continue
    g=gz(n); src=dict(r['src']); right=[k for k,v in src.items() if any(same(q,z) for q in v) and 'guess' not in k]
    if same(g,z): right.append('gaia')
    t=T.get(n); ir=''
    if t and t['test']:
        q=t['test']; sg=q['sig']
        if miss: ir=''
        elif sg is None: ir='no data at the line'
        elif sg>=5: ir='passed'
        elif sg<2 and q.get('ew5') and q['ew5']<=250: ir='against'
        else: ir='no decision'
        c['ir '+(ir or 'miss')]+=1
        if ir=='passed': c['free search agrees' if same(t['free'][0],z,.03) else 'free search differs']+=1
        for w in t['wrong']:
            if w[1] is not None: c['wrong tested']+=1; c['wrong passed']+=w[1]>=5
    rr=dict(name=nm(r),ra=round(r['ra'],6),dec=round(r['dec'],6),G=r['G'],desi_targetid=r['t'],desi_program=r['sp'],desi_type=r['cls'],desi_z=r['desi'],z=z,grade={'s':'sure','p':'probable'}[s],kind='gamma-ray jet (blazar), distance of the galaxy in its light' if n in (61,390) else 'quasar behind or beside a star' if r.get('kind')=='b' or n in (13,233,250,373,423,459,327) else 'quasar',right_elsewhere=' '.join(right),milliquas_z=(src.get('milliquas') or src.get('milliquas guess') or [''])[0],sloan_z=' '.join(str(round(x,3)) for x in src.get('sloan',[])),ned_z=' '.join(str(round(x,3)) for x in src.get('ned',[])),gaia_z='' if g is None else round(g,3),infrared=ir,h_alpha_sigma='' if not t or not t['test'] or t['test']['sig'] is None or miss else t['test']['sig'],h_alpha_z='' if not t or not t['test'] or miss else t['test']['z'],free_z='' if not t else t['free'][0],free_sigma='' if not t else t['free'][1],note=note,_n=n)
    out.append(rr); c['quasars, DESI wrong']+=1; c['someone has it' if right else 'nobody']+=1
    if not right: c['nobody '+rr['grade']]+=1; c['nobody no z anywhere']+=not(rr['sloan_z'] or rr['ned_z'] or rr['milliquas_z']!=''); c['nobody not in milliquas']+=not r['mq']; c['nobody star']+=r['cls']=='STAR'
out.sort(key=lambda r:r['z']); json.dump(out,open('final.json','w'))
with open('misfits.csv','w',newline='',encoding='utf8') as f:
    w=csv.DictWriter(f,[k for k in out[0] if k[0]!='_'],extrasaction='ignore'); w.writeheader(); w.writerows(out)
if __name__=='__main__':
    for k,v in sorted(c.items()): print(k,v)
    print('against / no decision:',[(o['_n'],o['z'],o['grade'],o['h_alpha_sigma'],o['h_alpha_z'],o['free_z'],o['free_sigma'],o['infrared']) for o in out if o['infrared'] in('against','no decision','no data at the line')]); print('passed but free differs',[(o['_n'],o['z'],o['h_alpha_sigma'],o['free_z'],o['free_sigma']) for o in out if o['infrared']=='passed' and not same(o['free_z'],o['z'],.03)])
