# real share of the first scan in the summed exposure at each place, from the neighbours seen in both lists (counts DR1 / counts DR2), and the weakest neighbour that scan 1 still listed -> share.json
import json,csv,glob,math,os,numpy as np
from scipy.stats import poisson
T=json.load(open('tab.json')); C={}
def tab(k,q):
    if (k,q) not in C:
        L=[]; f=f'../{k}/ra_{q:03d}.tsv'
        if os.path.exists(f):
            for r in csv.DictReader(open(f),delimiter='\t'):
                try: L.append((float(r['RA_ICRS']),float(r['DE_ICRS']),float(r['MLcts1']),float(r.get('MLExp1') or 0),r.get('UIdDR1','').strip(),float(r.get('EXTLike') or r.get('ExtLike') or 0)))
                except (ValueError,TypeError): pass
        C[k,q]=L
    return C[k,q]
def near(k,a,d,R):
    w=R/math.cos(math.radians(d)); return [(math.hypot(((x[0]-a+180)%360-180)*math.cos(math.radians(d)),x[1]-d),)+x for q in {int(((a+s*w)%360)//4*4) for s in (-1,-.5,0,.5,1)} for x in tab(k,q) if abs(x[1]-d)<R and math.hypot(((x[0]-a+180)%360-180)*math.cos(math.radians(d)),x[1]-d)<R]
O={}
for t in T:
    a,d=t['ra'],t['dec']; R=.75 if abs(d)<75 else 1; A=near('ero',a,d,R); B=near('ero3',a,d,R); m=[]
    for y in B:
        if y[3]<30 or y[0]<.01: continue
        z=[x for x in A if math.hypot((x[1]-y[1])*math.cos(math.radians(d)),x[2]-y[2])*3600<12]
        if z: m.append((z[0][3],y[3]))
    # unbiased: take all DR2 neighbours with many counts, also those without a DR1 entry as 0
    big=[(next((x[3] for x in A if math.hypot((x[1]-y[1])*math.cos(math.radians(d)),x[2]-y[2])*3600<12),0),y[3]) for y in B if y[3]>=60 and y[0]>.01 and y[6]==0]
    r=np.array([p/q for p,q in big]); f=float(np.median(r)) if len(r)>=3 else None; low=sorted(x[3] for x in A)[:3]
    if t['c1']==0 and f: lam=t['counts']*f; lim=max(8,low[1] if len(low)>1 else 8); p=float(poisson.cdf(int(lim)-1,lam))
    elif f: p=float(poisson.cdf(t['c1'],t['counts']*f)); lam=t['counts']*f; lim=None
    else: p=lam=lim=None
    O[t['n']]=dict(f=f,n=len(big),low=low,p=p,lam=lam,lim=lim,none=int(sum(x==0 for x,_ in big)))
json.dump(O,open('share.json','w'))
for t in T[:40]:
    o=O[t['n']]; print(t['n'].split('J')[1],'%.0f(%.0f)'%(t['counts'],t['c1']),'share',o['f'] and round(o['f'],2),'from',o['n'],'missing in DR1',o['none'],'weakest listed',[round(x,1) for x in o['low']],'expected',o['lam'] and round(o['lam'],1),'P old %.1e'%t['p0'],'P new','%.1e'%o['p'] if o['p'] is not None else None)
print('--- fainter neighbours, sum of counts')
for t in T:
    k=t['n'].split('J')[1]
    if k[:6] not in ('064835','093642','051530','204948','050153','031150','043409','083648','041516','093041'): continue
    a,d=t['ra'],t['dec']; R=1.2; A=near('ero',a,d,R); B=[y for y in near('ero3',a,d,R) if y[3]>=30 and y[0]>.01 and y[6]==0]
    m=[(next((x[3] for x in A if math.hypot((x[1]-y[1])*math.cos(math.radians(d)),x[2]-y[2])*3600<12),0),y[3]) for y in B]; s=sum(p for p,q in m)/sum(q for p,q in m); rng=np.random.default_rng(0); bs=[]
    for _ in range(2000): i=rng.integers(0,len(m),len(m)); bs.append(sum(m[j][0] for j in i)/sum(m[j][1] for j in i))
    lo=float(np.percentile(bs,5)); lam=t['counts']*s; print(k,'neighbours',len(m),'without DR1 entry',sum(p==0 for p,q in m),'share %.2f (5%% low %.2f)'%(s,lo),'expected %.0f'%lam,'P(<8 or as seen) %.1e, with the low share %.1e'%tuple(poisson.cdf(max(7,t['c1']),t['counts']*f) for f in (s,lo)))
