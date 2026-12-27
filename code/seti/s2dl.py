# Gaia DR4 asteroid visits, one row per transit, by range of minor planet number
import sys,time,os; from gq import q
os.makedirs('s2',exist_ok=True)
def go(a,b):
    f=f's2/{a:07d}_{b:07d}.csv'
    if os.path.exists(f): return
    for k in range(5):
        t=time.time();r=q(f"SELECT s.number_mp,o.transit_id,AVG(o.epoch) AS ep,AVG(o.ra) AS ra,AVG(o.dec) AS dec,AVG(o.g_mag) AS g,AVG(o.g_mag_reduced) AS gr,AVG(o.phase_angle) AS ph,AVG(o.x_gaia) AS x,AVG(o.y_gaia) AS y,AVG(o.z_gaia) AS z,AVG(o.g_flux_error/o.g_flux) AS fe,COUNT(*) AS n FROM gaiadr4.sso_source s JOIN gaiadr4.sso_observation o USING(source_id) WHERE s.number_mp>={a} AND s.number_mp<{b} AND o.g_mag IS NOT NULL GROUP BY s.number_mp,o.transit_id")
        if r.startswith('number_mp'): break
        print(a,b,r[-200:],flush=True);time.sleep(15)
    else: return
    n=r.count('\n')-1;print(a,b,n,round(time.time()-t,1),'s',flush=True)
    if n>=2000 and n%1000==0 and b-a>1: m=(a+b)//2;go(a,m);go(m,b);return
    open(f,'w').write(r)
if __name__=='__main__': go(int(sys.argv[1]),int(sys.argv[2]))
