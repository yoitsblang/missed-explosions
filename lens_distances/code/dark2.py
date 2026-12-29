import json,math,numpy as np
from scipy.stats import spearmanr
from dark_c import Dc
S={'J0907+6224':None}
O=json.load(open('spx/dark.json')); c=299792.458
def sig(sep,zs,zl): a,b=Dc(zl),Dc(zs); return c*math.sqrt(sep/2/206264.806/(4*math.pi)*b/(b-a))
def ME(sep,zs,zl): a,b=Dc(zl),Dc(zs); dl=a/(1+zl); th=sep/2/206264.806; return (c**2/(4*4.30091e-9))*th*th*dl*b/(b-a)     # suns
def lin(P): x=np.array([p[0] for p in P]); y=np.array([p[1] for p in P]); s,i=np.polyfit(x-11.3,y,1); return s,i
for o in O: o['s']=sig(o['sep'],o['zs'],o['zl']); o['ME']=ME(o['sep'],o['zs'],o['zl']); o['P']=(math.log10(o['LH']),math.log10(o['s']))
C=[o for o in O if o['kind']=='control']; N=[o for o in O if o['kind']=='new']; T=[o for o in O if o['kind']=='published too']
s,i=lin([o['P'] for o in C]); res=lambda P:P[1]-(s*(P[0]-11.3)+i)
rc=np.array([res(o['P']) for o in C]); rn=np.array([res(o['P']) for o in N]); rt=np.array([res(o['P']) for o in T]); mad=lambda r:1.4826*np.median(abs(r-np.median(r)))
print('control %d: log sigma = %.3f + %.3f (log L - 11.3); scatter %.3f (robust %.3f)'%(len(C),i,s,rc.std(ddof=2),mad(rc)))
print('new %d: mean %.3f scatter %.3f (robust %.3f) | published too %d: mean %.3f scatter %.3f'%(len(N),rn.mean(),rn.std(ddof=1),mad(rn),len(T),rt.mean(),rt.std(ddof=1)))
print('PASS' if rn.std(ddof=1)<=1.5*rc.std(ddof=2) and abs(rn.mean())<=.05 else 'FAIL')
# shuffled distances: light scales with DL^2 and with template colour (left out)
rng=np.random.default_rng(9); z=np.array([o['zl'] for o in N]); out=[]
for _ in range(2000):
    while True:
        p=rng.permutation(z)
        if all(q<o['zs']-.15 for q,o in zip(p,N)): break
    r=[]
    for q,o in zip(p,N): f=(Dc(q)*(1+q)/(Dc(o['zl'])*(1+o['zl'])))**2*(1+o['zl'])/(1+q); r.append(res((math.log10(o['LH']*f),math.log10(sig(o['sep'],o['zs'],q)))))
    out.append(np.std(r,ddof=1))
print('shuffled: scatter median %.3f; as small as real: %d of 2000'%(np.median(out),(np.array(out)<=rn.std(ddof=1)).sum()))
for o in sorted(O,key=lambda o:-abs(res(o['P'])))[:8]: print('  far off:',o['name'],o['kind'],'zl',o['zl'],'sigma %.0f logL %.2f res %+.2f'%(o['s'],o['P'][0],res(o['P'])))
json.dump([{k:(v if not isinstance(v,tuple) else list(v)) for k,v in o.items()} for o in O],open('spx/dark2.json','w'))
