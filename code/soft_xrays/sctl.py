# season test on ZTF data-release light curves: my X-ray galaxies and ordinary quiet galaxies of the same brightness and sky (ctl_gal.json), same rule -> sctl.json
# rule: one season (Aug-Jul) whose green light is >=0.15 mag above the median of the other seasons at >=4 sigma AND red >=0.04 mag at >=3 sigma
import json,csv,random,numpy as np
from snad import cone
def test(ra,de):
    j=cone(ra,de,1.5)
    if 'err' in j: return {'err':j['err'][:60]}
    B={}
    for o,v in j.items():
        if not isinstance(v,dict): continue
        f=v['meta']['filter']; p=np.array([(x['mjd'],x['mag'],x['magerr']) for x in v['lc'] if x.get('catflags',0)==0])
        if f not in('zg','zr') or len(p)<12: continue
        d=np.floor(p[:,0]); N=np.array([(t,np.median(p[d==t,1]),np.median(p[d==t,2])/np.sqrt((d==t).sum())) for t in np.unique(d)]); y=np.floor((N[:,0]-58331)/365.25); S={}
        for s in np.unique(y):
            w=N[y==s]
            if len(w)>=4: S[int(2018+s)]=(np.median(w[:,1]),1.25*max(1.4826*np.median(abs(w[:,1]-np.median(w[:,1]))),np.median(w[:,2]))/np.sqrt(len(w)),len(w))
        if len(S)<3: continue
        for s in S:
            z=[S[k][0] for k in S if k!=s]; m=S[s][0]-np.median(z); e=np.hypot(np.hypot(S[s][1],1.25*1.4826*np.median(abs(np.array(z)-np.median(z)))/np.sqrt(len(z))),.015); B.setdefault(s,{}).setdefault(f,[]).append((m,e,S[s][2]))
    R={}
    for s,q in B.items():
        R[s]={f:(round(float(sum(m/e**2 for m,e,_ in L)/sum(1/e**2 for _,e,_ in L)),3),round(float(sum(1/e**2 for _,e,_ in L)**-.5),3),sum(n for *_,n in L)) for f,L in q.items()}
    return R
def hit(R): return [(s,q) for s,q in R.items() if isinstance(q,dict) and 'zg' in q and 'zr' in q and q['zg'][0]<=-.15 and q['zg'][0]/q['zg'][1]<=-4 and q['zr'][0]<=-.04 and q['zr'][0]/q['zr'][1]<=-3]
if __name__=='__main__':
    import os; F='sctl.json'; O=json.load(open(F)) if os.path.exists(F) else {'mine':{},'ctl':{}}
    for g in csv.DictReader(open('out/list.csv',encoding='utf8')):
        n=g['xray_source']; de=float(g['galaxy_dec_deg'])
        if de>-30 and n not in O['mine']:
            O['mine'][n]=R=test(float(g['galaxy_ra_deg']),de)
            if hit(R): print('MINE',n,hit(R),flush=True)
    O['mine'].setdefault('AT2019swl',test(87.60553,-23.4862)); print('swl',hit(O['mine']['AT2019swl']),flush=True); json.dump(O,open(F,'w'))
    G=json.load(open('ctl_gal.json')); random.seed(5); L=[tuple(g) for v in G.values() for g in random.sample(v,min(25,len(v)))]; random.shuffle(L); print('control',len(L),flush=True)
    for i,(a,d,r) in enumerate(L):
        k=f'{a}_{d}'
        if k in O['ctl']: continue
        O['ctl'][k]=R=test(a,d)
        if hit(R): print('CTL',i,k,r,hit(R),flush=True)
        if i%25==0: json.dump(O,open(F,'w')); print(i,flush=True)
    json.dump(O,open(F,'w')); print('END',flush=True)
