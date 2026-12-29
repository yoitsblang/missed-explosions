# BOTH TELESCOPES: at least one answer below the limit, both best answers equal within .002 in log(1+z)
import json,math,collections,numpy as np
c=json.load(open('cand.json')); a=json.load(open('cand_sv.json')); I=[i for i in a if i in c]; L=lambda z:math.log1p(z)
za={i:L(a[i]['z']) for i in I}; zc={i:L(c[i]['z']) for i in I}
W=[i for i in I if not(a[i]['typ'] and c[i]['typ'])]; print('both',len(I),'one weak',len(W))
hit=[i for i in W if abs(za[i]-zc[i])<.002]
rng=np.random.default_rng(5); n=t=0
for i in W:
    o=[j for j in I if j!=i]; o=rng.choice(o,min(200,len(o)),replace=False); n+=sum(abs(za[j]-zc[i])<.002 for j in o); t+=len(o)
print('hits',len(hit),'expected by chance',round(n/t*len(W),2))
allz=[za[j] for j in I]+[zc[j] for j in I]
for i in sorted(hit):
    sh=sum(abs(x-zc[i])<.002 for x in allz)-2
    print(i,'desi %.4f %s S%.1f E%.1f A%.1f'%(c[i]['z'],c[i]['typ'] or '-',c[i]['S'],c[i]['E'],c[i]['A']),'| sv %.4f %s S%.1f E%.1f A%.1f'%(a[i]['z'],a[i]['typ'] or '-',a[i]['S'],a[i]['E'],a[i]['A']),'| known',a[i]['known'],'theirs',a[i]['theirs'],'f',a[i]['flag'],'pipe',a[i]['pipe'],'desi tab',round(c[i]['desi'],4),c[i]['dt'],'| shared by',sh)
