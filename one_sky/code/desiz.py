import sys,json,csv,io,numpy as np; sys.path.insert(0,'TOOLS'); from dl import dl
from concurrent.futures import ThreadPoolExecutor as T
from prep import table,better
S=better(table()); I=[i for i,s in S.items() if s['zq']!='galaxy' and .012<s['z']<.12]; print(len(I),'without a measured galaxy')
def one(ch):
    o=[]
    for tab,ra,de,w in(('desi_dr1.zpix','mean_fiber_ra','mean_fiber_dec',"zwarn=0 and zcat_primary='t' and spectype='GALAXY'"),('sdss_dr17.specobj','ra','dec',"zwarning=0 and class='GALAXY'")):
        c=' or '.join(f"q3c_radial_query({ra},{de},{S[i]['ra']:.5f},{S[i]['dec']:.5f},{35/3600:.5f})" for i in ch); t=dl(f'select {ra} as ra,{de} as dec,z from {tab} where z between 0.005 and 0.14 and {w} and ({c})',100)
        if t.startswith('ERR'): print(tab,t[:200]); continue
        o+=[(float(r['ra']),float(r['dec']),float(r['z']),tab[:4]) for r in csv.DictReader(io.StringIO(t))]
    return o
C=[I[k:k+20] for k in range(0,len(I),20)]
with T(4) as x: R=sum(x.map(one,C),[])
print(len(R),'galaxies'); O={}
for i in I:
    s=S[i]; q=[(3600*float(np.hypot((g[0]-s['ra'])*np.cos(np.radians(s['dec'])),g[1]-s['dec'])),g[2],g[3]) for g in R]; q=sorted(x for x in q if x[0]<30); 
    if q: O[i]=q
json.dump(O,open('desiz.json','w')); d=[(q[0][1]-S[i]['z']) for i,q in O.items()]; print(len(O),'with a galaxy within 30 arcsec; agree within .012:',sum(any(abs(x[1]-S[i]['z'])<.012 for x in q) for i,q in O.items())); print(np.round(sorted(d),3)[:60])
