import json,numpy as np,collections
from score import *
G=json.load(open('groups.json')); K_=np.load('z_zpix-main-dark.npz')['K']; kz={str(r['TARGETID']):(float(r['Z']),int(r['ZWARN'])) for r in K_ if str(r['TARGETID']) in ctl}
def rep(nm,rows):
    c=collections.Counter()
    for t,(n,z,s),z0 in rows:
        c[(s,'none' if z is None else 'OK' if same(z,z0) else 'WRONG')]+=1
    print(nm,len(rows),dict(c)); return [(n,z,s,round(z0,3),t) for t,(n,z,s),z0 in rows if z is not None and not same(z,z0)]
def nedz(d): return [float(x[1]) for x in d.get('ned',[]) if x[1] not in('',None,'nan')]
if __name__=="__main__":
    b=rep('ordinary DESI quasars',[(t,E[t],kz[t][0]) for t in E if t in ctl]); [print('   ',x) for x in b]
    sd=[]; mq=[]; de=[]
    for t in E:
        if t in ctl: continue
        d=I[t]; q=[z for c,z,w in d.get('sdss',[]) if c=='QSO' and w==0]
        if q: sd.append((t,E[t],q[0]))
        if d.get('mq',{}).get('z'): mq.append((t,E[t],d['mq']['z']))
        de.append((t,E[t],d['z']))
    b=rep('Sloan DR20, quasar, no warning',sd); [print('   ',x,I[x[4]].get('mq',{}).get('z'),nedz(I[x[4]]),'DESI',I[x[4]]['z']) for x in b]
    b=rep('Milliquas',mq); [print('   ',x,'sdss',I[x[4]].get('sdss'),nedz(I[x[4]]),'DESI',I[x[4]]['z']) for x in b]
    b=rep('DESI itself',de)
