# merge both lists: who is wrong, who knew first
import json,glob,os,collections,numpy as np; l=lambda a,b:abs(np.log((1+a)/(1+b)))
L={j['id']:j for f in('list.json','list2.json') for j in json.load(open(f))}; R=[r for t in('run','b2') for f in glob.glob(f'race_{t}_*.json') for r in json.load(open(f))]; S={r['id']:r for r in json.load(open('res.json'))}; D=json.load(open('nedz.json')); X={}
for i,v in json.load(open('sdss20.json')): X.setdefault(i,[]).append(v)
import csv; RUT=[(float(o['ra_deg']),float(o['dec_deg']),float(o['z_new']),o['status']) for o in csv.DictReader(open('rut/objects.csv.patch.txt',encoding='utf8'))]
import re; DE={i:[float(m.group(1)) for n in v.get('name',[]) for m in [re.search(r'z = (-?[\d.]+)',n)] if m and 'STAR' not in n] for i,v in json.load(open('desi1.json')).items()}; FREE={r['id']:r for f in glob.glob('free_*.json') for r in json.load(open(f))}; HA=json.load(open('hasn.json')) if os.path.exists('hasn.json') else {}; EYE={'zb008','zb045','zb119','zb150','zb185','zb188','zb311'}; out=dict(wrong=[],right=[],open=[]); bad=[]
for r in R:
    j=L[r['id']]; r.update({k:j[k] for k in('name','ra','dec','rz','rn','type','set')}); s=S.get(r['id'],{}); r['strict']=bool(s.get('ok') and abs(s['d'])>.03); k='wrong' if r['W']>27.4 else 'right' if r['W']<-21 else 'open'; fr=FREE.get(r['id']); r['free']=bool(fr and fr['W']>51.6 and (fr['ha'] or 0)>=5); r['W_free']=fr['W'] if fr else None
    if r['free']: r['za']=fr['zf']; k='wrong'
    sd=[float(v['z']) for v in X.get(r['id'],[]) if v['class']=='QSO' and v['zwarning']=='0']; r['sdss20']=sd[0] if sd else None; de=DE.get(r['id'],[]); r['desi']=de[0] if de else None; ned=[(float(x[2]),x[3],x[4]) for x in D.get(r['id'],[]) if x[2]]; r['ned']=ned
    ru=[q for q in RUT if abs(q[1]-r['dec'])<.001 and abs((q[0]-r['ra'])*np.cos(np.radians(r['dec'])))<.001]; r['rut']=ru[0][2] if ru else None
    if k=='wrong':
        w=[]
        if sd: w.append('SDSS DR20' if l(sd[0],r['za'])<.03 else '!SDSS DR20 says %.3f'%sd[0])
        if de: w.append('DESI DR1' if l(de[0],r['za'])<.03 else '!DESI DR1 says %.3f'%de[0])
        w+= [f'NED {a[1]}' for a in ned if l(a[0],r['za'])<.03]
        if r['rut'] and l(r['rut'],r['za'])<.03: w.append('R. Bhosale 2026 (Skydex 3329)')
        r['known']='; '.join(w); 
        if any(a.startswith('!') for a in w): bad.append((r['id'],r['name'],r['zp'],round(r['za'],3),w))
    elif sd: r['agree']='old' if l(sd[0],r['zp'])<.03 else 'new' if l(sd[0],r['za'])<.03 or l(sd[0],r['zq'])<.03 else 'third'
    if k=='wrong': h=HA.get(r['id'],(None,None)); r['ha_new'],r['ha_old']=[q[0] if q else None for q in h]; r['ha_new']=round(fr['ha'],1) if r['free'] else r['ha_new']; r['mine']=r['za']; spec=[a for a in sd+de if l(a,r['zp'])>.03]+[a[0] for a in ned if l(a[0],r['za'])<.03]; r['cls']='A' if (spec or ((r['ha_new'] or 0)>=5 and r['id'] not in EYE)) else 'B'; pass
    if de and k!='wrong': r['agree_desi']='old' if l(de[0],r['zp'])<.03 else 'new' if l(de[0],r['za'])<.03 or l(de[0],r['zq'])<.03 else 'third'
    out[k].append(r)
out['wrong'].sort(key=lambda r:-r['W']); json.dump(out,open('final.json','w'))
if __name__=='__main__':
    print('class A (hydrogen seen or a real spectrum agrees), B (race only):',collections.Counter(r['cls'] for r in out['wrong']))
    print({k:len(v) for k,v in out.items()},'bright/faint wrong',sum(r['set']=='B' for r in out['wrong']),sum(r['set']=='B2' for r in out['wrong'])); w=out['wrong']; print('clash with a DR20 spectrum:',bad); t=[r for r in w if r['sdss20']]; print('wrong ones with a DR20 spectrum',len(t),'agree with mine',sum(l(r['sdss20'],r['za'])<.03 for r in t),'median difference in 1+z %.4f'%np.median([l(r['sdss20'],r['za']) for r in t]) if t else '')
    for k in('right','open'): print(k,'with DR20 spectrum: it supports',collections.Counter(r.get('agree') for r in out[k] if r.get('agree')))
    print('known from a real spectrum before',sum(bool(r['known']) for r in w),'only rough (Gaia) before',sum(not r['known'] for r in w)); nn=[r for r in w if not r['known']]; print('of these: NED still old',sum(any(l(a[0],r['zp'])<.03 for a in r['ned']) for r in nn),'NED nothing',sum(not r['ned'] for r in nn))
    t=[r for r in w if r['desi']]; print('DESI: wrong ones with a spectrum',len(t),'agree with mine',sum(l(r['desi'],r['mine'])<.03 for r in t),'agree with old',[(r['id'],r['name'],r['zp'],r['mine'],r['desi'],round(r['W'])) for r in t if l(r['desi'],r['mine'])>=.03])
    for k in('right','open'): print(k,'with DESI: it supports',collections.Counter(r.get('agree_desi') for r in out[k] if r.get('agree_desi')),[(r['id'],r['name'],r['zp'],round(r['za'],3),r['desi'],round(r['W'])) for r in out[k] if r.get('agree_desi') in(('new','third') if k=='right' else ())])
    c=collections.Counter(r['rz'] for k in out for r in out[k]); ww=collections.Counter(r['rz'] for r in w); dec=collections.Counter(r['rz'] for k in('wrong','right') for r in out[k]); print('source: wrong / decided / suspects'); print({k:(v,dec[k],c[k]) for k,v in ww.most_common(25)})
