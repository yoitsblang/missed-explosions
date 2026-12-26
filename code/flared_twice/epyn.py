import json,datetime as D,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as md
R='../../'; G,A=plt.subplots(1,3,figsize=(14,4.4),gridspec_kw=dict(width_ratios=[1.4,1.4,1])); W=open(R+'ZTF22aavepyn.csv','w',newline='\n'); W.write('filter,day,microjansky,error,east_arcsec,north_arcsec\n'); P={}
for f,c,l in(('zg','#2a9d50','green'),('zr','#d1495b','red')):
    for r in json.load(open(f'../../holes/fp_two_epyn_{f}.json')).values():
        F,e=r['flux']*.3631,r['err']*.3631; ok=r['flux']>5*r['err'] and r['flux']>12; W.write(f"{l},{r['day']},{F:.1f},{e:.1f},{r['e'] if ok else ''},{r['n_'] if ok else ''}\n"); d=D.date.fromisoformat(r['day'])
        for a,(p,q) in zip(A,(('2022-06-01','2022-11-01'),('2024-05-25','2024-10-25'))):
            if p<r['day']<q: a.errorbar(d,F,e,fmt='o',color=c,ms=6)
        if ok and r['flux']>8*r['err']: A[2].plot(r['e'],r['n_'],'o' if r['day']<'2023' else 's',color='#0077b6' if r['day']<'2023' else '#e07a00',ms=8); P.setdefault(r['day'][:4],[]).append((r['e'],r['n_'],F/e))
for a,t in zip(A,('First, July 2022','Second, August 2024')): a.axhline(0,color='#999',lw=.7); a.set_title(t); a.set_ylim(-14,28); a.xaxis.set_major_locator(md.MonthLocator()); a.xaxis.set_major_formatter(md.DateFormatter('%b')); a.spines[['top','right']].set_visible(False); a.grid(alpha=.2)
A[0].set_ylabel('added light (microjansky), green and red'); a=A[2]; a.set_aspect('equal'); a.set_xlim(1.2,-1.2); a.set_ylim(-1.2,1.2); a.set_title('Where (blue: 2022, orange: 2024)'); a.set_xlabel('arcsec east'); a.set_ylabel('arcsec north'); a.grid(alpha=.25)
for y,v in P.items(): v=np.array(v); print(y,len(v),np.average(v[:,:2],axis=0,weights=v[:,2]),v[:,:2].std(0)/np.sqrt(len(v)))
plt.tight_layout(); plt.savefig(R+'ZTF22aavepyn.jpg',dpi=85,pil_kwargs=dict(quality=90))
