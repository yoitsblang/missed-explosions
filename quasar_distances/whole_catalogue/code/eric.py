import numpy as np,collections as C,csv
M=dict(np.load('mq.npz'));F=np.load('final.npz');G=np.load('gaia.npz');z=M['z'];S,V,D,st=F['S'],F['V'],F['D'],F['st'];ref=M['ref']
e=lambda a,b:np.abs(a-b)/(1+b);f=np.isfinite
cand=(M['cls']=='')|(M['cls']=='S');c=csv.DictReader(open('out/candidates_with_spectra.csv',encoding='utf8'));says={(r['name'],r['ra']):r['spectrum_says'] for r in c}
k=C.Counter(says.get((M['name'][i],f"{M['ra'][i]:.6f}"),'none') for i in np.where(cand)[0]);print('the 66,026 candidates',cand.sum(),k)
k=C.Counter(says.get((M['name'][i],f"{M['ra'][i]:.6f}"),'none') for i in np.where(~cand&(M['grp']!='P'))[0]);print('others without z',k)
for r in('DR16QN','DR16Q','DR16','DESEDR','DESVI','DR14Q','DR18Q'):
    m=(M['grp']=='P')&(ref==r)
    o=S if r.startswith('DR1') else D;oth=[V,D] if r.startswith('DR1') else [S,V]
    x=m&f(o)&(e(o,z)>.03);h=np.zeros(len(z),bool);s=h.copy();t=h.copy()
    for q in oth:t|=x&f(q);h|=x&f(q)&(e(q,z)<=.01);s|=x&f(q)&(e(q,o)<=.01)
    print(r,'rows',m.sum(),'differs from its own survey by >.03:',x.sum(),'| other survey looked:',t.sum(),'backs Milliquas',(h&~s).sum(),'backs the survey value',(s&~h).sum(),'both/neither',(t&~(h^s)).sum(),'| status',dict(C.Counter(st[m&(st!='open')&F['any_']])),'open',(m&F['any_']&(st=='open')).sum())
o=F['any_']&(st=='open');print('open: size>.1',(o&(np.nanmax([np.nan_to_num(e(q,z)) for q in(S,V,D)],0)>.1)).sum())
