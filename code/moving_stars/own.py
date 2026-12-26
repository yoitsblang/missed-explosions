import csv,glob,math,numpy as np,datetime as dt
R='../../'; A=[]; I=[]
for f in ['pm500.csv','pm250.csv']+sorted(glob.glob('pp_*.csv')):
    for l in open(f):
        if l[0]=='s': continue
        p=l.rstrip('\n').split(','); I.append(p[0]); A.append([float(x) if x and x!='null' else np.nan for x in p[1:7]])
A=np.array(A); I=np.array(I); k=np.argsort(A[:,1]); A=A[k]; I=I[k]; D=A[:,1]; tot=0
for f in glob.glob(R+'**/*.csv',recursive=True):
    if 'fast_stars' in f or 'moving_stars' in f: continue
    try: rows=list(csv.DictReader(open(f,encoding='utf8')))
    except Exception: continue
    if not rows or 'ra_deg' not in rows[0]: continue
    n=0
    for r in rows:
        try: a,d=float(r['ra_deg']),float(r['dec_deg'])
        except Exception: continue
        n+=1; c=math.cos(math.radians(d)); t=next((r[q] for q in r if q and ('brightest' in q or 'date' in q or 'first' in q) and r[q] and r[q][:2]=='20' and len(r[q])>=7),'2018-06'); y=int(t[:4])+(int(t[5:7])-.5)/12 if t[4:5]=='-' else 2020
        p,q=np.searchsorted(D,[d-60/3600,d+60/3600]); X=((A[p:q,0]-a+540)%360-180)*c*3600+A[p:q,2]/1000*(y-2016); Z=(D[p:q]-d)*3600+A[p:q,3]/1000*(y-2016); s=np.hypot(X,Z)
        for i in np.where(s<3)[0]: print(f[len(R):],r.get('name') or r.get('ztf_object') or r.get('our_object'),t,'sep %.2f'%s[i],I[p+i],'pm %.2f'%(np.hypot(*A[p+i,2:4])/1000),'G',A[p+i,5])
    tot+=n; print(f[len(R):],n)
print(tot)
