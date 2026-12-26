# colour of each clean flash (green/red, corrected for Milky Way dust): near peak, 40-120 d, 120-300 d after it; days above half   -> ir/col.json
import json,csv,re,os,urllib.request,numpy as np,irplot as P
def ratio(Z,a,b,f):
    # paired in 12-day bins
    if 'g' not in Z or 'r' not in Z: return None
    G,R=[{int(x[0]//12):x for x in Z[k][0] if a<=x[0]<b and x[2]<15} for k in 'gr']; k=[q for q in G if q in R]
    if not k: return None
    g=np.array([G[q][1:3] for q in k]); r=np.array([R[q][1:3] for q in k]); g=np.c_[g[:,0],np.hypot(g[:,1],1.5)]; r=np.c_[r[:,0],np.hypot(r[:,1],1.5)]; gs,ge=g[:,0].sum(),np.sqrt((g[:,1]**2).sum()); rs,re_=r[:,0].sum(),np.sqrt((r[:,1]**2).sum())
    if rs<3*re_: return None
    q=gs/rs; return round(q*f,2),round(f*abs(q)*np.hypot(ge/max(abs(gs),1e-3),re_/rs),2),len(k)
if __name__=='__main__':
    L=[r for r in csv.DictReader(open('dg_out/flashes.csv',encoding='utf8')) if r['group'] in('clean','weak')]; C={d['n'].split()[-1]:d for d in json.load(open('ir/class.json'))}; yr=lambda t:2018+(t-58119)/365.25
    E=json.load(open('ir/ebv.json')) if os.path.exists('ir/ebv.json') else {}
    for r in L:
        if r['name'] in E: continue
        try: s=urllib.request.urlopen(urllib.request.Request(f"https://irsa.ipac.caltech.edu/cgi-bin/DUST/nph-dust?locstr={r['ra_deg']}+{r['dec_deg']}+equ+j2000".replace('+-','+-'),headers={'User-Agent':'research script'}),timeout=60).read().decode(); E[r['name']]=float(re.search(r'<meanValueSandF>\s*([\d.]+)',s).group(1))
        except Exception as e: print(r['name'],repr(e)[:80])
    json.dump(E,open('ir/ebv.json','w')); O={}
    for r in L:
        n=r['name']; d=C[n]; f=10**(.4*(3.17-2.27)*E.get(n,0)); q=lambda t,i0=d['ir']:(yr(t)>i0+2.2)|(yr(t)<i0-1.3); Z=P.ztf(d['n'],12,q); b=r['band']; tp=58119+(d[b]['year']-2018)*365.25
        v=Z[b][0]; m=(v[:,3]>1)&(abs(v[:,0]-tp)<500); w=v[m]; pk=d[b]['peak']; a=w[w[:,1]>pk/2]; O[n]=dict(ebv=E.get(n),pk=ratio(Z,tp-25,tp+25,f),l1=ratio(Z,tp+25,tp+120,f),l2=ratio(Z,tp+120,tp+320,f),half=round(float(np.ptp(a[:,0]))) if len(a)>1 else 0); print(n.ljust(20),r['group'],r['redshift'].ljust(7),'W12',r['wise_w1_minus_w2_before'],'peak',pk,O[n],r['anilkumar_2026'],r['van_velzen_2024'])
    json.dump(O,open('ir/col.json','w'))
