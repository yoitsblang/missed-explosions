# sweep rows near 2MASS galaxies and in no list
import sys,csv,glob,json,os,numpy as np; sys.path[:0]=['F:/Clusters/nova/sn']; import match,osc
f=lambda x: float(x) if x not in('',None,'null') else np.nan
c='F:/Clusters/nova/sn/xsc.npy'
if not os.path.exists(c):
    G=[(f(r['ra']),f(r['dec']),f(r['r_ext']),f(r['k_m_ext'])) for k in range(6) for r in csv.DictReader(open(f'F:/Clusters/nova/sn/xsc_{k}.csv'))]; G=np.array(G); np.save(c,G[np.argsort(G[:,1])])
G=np.load(c)
class Near:
    def __init__(s,X): s.X=sorted(X,key=lambda x:x[1]); s.a=np.array([x[0] for x in s.X]); s.d=np.array([x[1] for x in s.X])
    def __call__(s,a,d,r):
        i,j=np.searchsorted(s.d,[d-r/3600,d+r/3600]); q=np.hypot(((s.a[i:j]-a+180)%360-180)*np.cos(np.radians(d)),s.d[i:j]-d)*3600; return sorted((round(float(v),1),i+k) for k,v in enumerate(q) if v<r)
A=[(float(l[2]),float(l[3]),'ALERT '+l[0]) for l in csv.reader(open('F:/Clusters/lists/novae/galerts.csv',encoding='utf8')) if l and not l[0].startswith('#')]
def main():
    K=Near(A+[(x[0],x[1],'OSC '+x[2]) for x in osc.rows()]+[(x[0],x[1],'ROCH '+str(x[2])) for x in match.rows()]); R={}
    for p in glob.glob('F:/Clusters/pn/nw_192_*.csv')+glob.glob('F:/Clusters/pn/nv_192_*.csv'):
        for r in csv.DictReader(open(p)): R[r['source_id']]=r
    out=[]; n=dict(rows=len(R),span=0,moving=0,known=0,gal=0)
    for s,r in R.items():
        if f(r['time_duration_g_fov'])>800: continue
        n['span']+=1; a,d=f(r['ra']),f(r['dec']); pl,e=f(r['parallax']),f(r['parallax_error'])
        if e==e and e>0 and pl/e>5: n['moving']+=1; continue
        k=K(a,d,10); i,j=np.searchsorted(G[:,1],[d-90/3600,d+90/3600]); q=np.hypot(((G[i:j,0]-a+180)%360-180)*np.cos(np.radians(d)),G[i:j,1]-d)*3600; z=[(float(v),float(G[i+m,2]),float(G[i+m,3])) for m,v in enumerate(q) if v<max(8,1.6*G[i+m,2])]
        if k: n['known']+=1
        if z: n['gal']+=1
        out.append(dict(id=s,ra=a,dec=d,l=f(r['l']),b=f(r['b']),known=K.X[k[0][1]][2] if k else '',gal=min(z,key=lambda g:g[0]/g[1]) if z else None,mn=f(r['min_mag_g_fov']),rg=f(r['range_mag_g_fov']),n=int(f(r['num_selected_g_fov'])),dur=f(r['time_duration_g_fov']),ab=f(r['abbe_mag_g_fov']),cl=r['phot_variable_best_class'],pm=[f(r['pmra']),f(r['pmdec'])]))
    json.dump(out,open('F:/Clusters/nova/sn/cand.json','w')); return n,out
if __name__=='__main__':
    n,o=main(); print(n); g=[x for x in o if x['gal']]; print('near a galaxy',len(g),'of them known',sum(bool(x['known']) for x in g)); 
    for x in sorted([x for x in g if not x['known']],key=lambda x:x['mn']): print(x['id'],'%.5f %.5f'%(x['ra'],x['dec']),'b %.0f'%x['b'],'G %.1f range %.1f n %d span %.0f d abbe %.2f'%(x['mn'],x['rg'],x['n'],x['dur'],x['ab']),x['cl'] or '-','galaxy %.0f" off, radius %.0f", K %.1f'%x['gal'])
