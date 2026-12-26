# soft X-ray sources on quiet galaxies: join, cut, list
import json
Q=json.load(open('pre.json')); C=json.load(open('cp3.json')); f=lambda x:float(x) if x not in('',None) else None; O=[]; import collections; N=collections.Counter()
for r in Q:
    c=C.get(r['n'])
    if c is None: N['not asked']+=1; continue
    c=[x for x in c if x['matchflag']=='1'] or c
    if not c: N['no counterpart row']+=1; continue
    x=c[0]; b=r['b']; t=sum(b)
    if t<=0: N['no band counts']+=1; continue
    hard=(b[2]+b[3])/t
    if x.get('FlagOpt')=='1' or x.get('FSpSNR')=='1' or x.get('FSpBPS')=='1': N['flag']+=1; continue
    if x['Gmov5sigma']=='1' or int(x['ClGalExgal'] or 0)<=0 or x['Skngal']=='1': N['star']+=1; continue
    if x['ClJetted'] not in('0',''): N['jet']+=1; continue
    w=f(x['W1-W2']); 
    if x['LS10type']=='PSF': N['point']+=1; continue
    if w is not None and w>-.25: N['AGN colour']+=1; continue
    if f(x['pany'])<.05: N['no good match']+=1; continue
    N['kept']+=1; O.append(dict(r,x=x,w=w,hard=hard))
print(N,'known',sum(bool(r['extra'] or r['paper']) for r in O)); json.dump(O,open('sel.json','w'))
for r in sorted(O,key=lambda r:(r['hard'],-r['c3'])):
    x=r['x']; print(r['n'],'%.5f %.5f'%(r['ra'],r['dec']),'cts %.0f(%.0f) b %s sig %.1f'%(r['c3'],r['c1'],r['b'],r['sig']),'|',x['LS10type'],'r',x['r0mag'][:5],'g-r',x['g-r'][:5],'W',x['W1-W2'][:5],'sep',x['SepLS10ERO'][:4],'±%.1f'%r['err'],'pany',x['pany'][:4],'z',x['zS'][:6],x['SimbadName'],x['MTypeS'],'EXTRA' if r['extra'] else '',r['extra'] or '',r['paper'] or '')
