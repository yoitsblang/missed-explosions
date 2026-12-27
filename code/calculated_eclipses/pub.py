# final.json -> the public tables: stars.csv (what was seen) and forecast.csv (eclipses to come). Usage (venv): pub.py <outdir> <first MJD> <last MJD>
import json,sys,os,csv,numpy as np
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
from astropy.utils import iers
iers.conf.auto_download=False;iers.conf.iers_degraded_accuracy='ignore'
LEAVE={2272770494020883328}   # three stars: the simple clock does not hold there
def grade(r,good):
    # A: a second telescope or three rounds; B: two rounds in ZTF alone; C: one round in ZTF + TESS at the calculated time with the same depth; None: left out
    if r['orbZ']>=2: return 'A' if r['nT']>=1 or r['orbZ']>=3 else 'B'
    return ('A' if r['nT']>=2 else 'C') if str(r['id']) in good else None
def nice(t):
    import re
    out=[]
    for x in t.split('; '):
        if x.startswith('VSX: '):
            p=[a.strip() for a in x[5:].split('|')];n=re.sub('^KID 0*','KIC ',p[0]);q=p[2] if len(p)>2 else ''
            x=f"VSX as {n}, type {p[1]}"+(f", other period {float(q):.2f} d" if q else '')
        elif x.startswith('claimed by others') or x=='Kadlec 2026': continue
        if x.startswith('VSX as KIC 5456023') and any('5456023' in y for y in out): continue
        if x and x not in out: out.append(x)
    return '; '.join(out)
EARTH=EarthLocation.from_geocentric(0,0,0,u.m)
def ut(bjd,ra,dec):
    # barycentric MJD (TDB) -> UTC MJD at the centre of the Earth
    c=SkyCoord(ra*u.deg,dec*u.deg);t=Time(np.atleast_1d(bjd),format='mjd',scale='tdb',location=EARTH);g=t-t.light_travel_time(c,'barycentric');g=t-Time(g.mjd,format='mjd',scale='tdb',location=EARTH).light_travel_time(c,'barycentric');return g.utc.mjd
pct=lambda m:100*(1-10**(-.4*m))
def main(out,a,b):
    from geo import load
    F=json.load(open('final.json'));C=json.load(open('cat.json'));KN={k:nice(v) for k,v in json.load(open('known.json')).items()};good=set(json.load(open('onegood.json')));o=load();ix={i:k for k,i in enumerate(o['id'])};st=[];ev=[]
    for key,r in F.items():
        i=r['id']
        gr=grade(r,good)
        if i in LEAVE or gr is None: continue
        k=ix[i];ra,dec,G=o['ra'][k],o['dec'][k],o['gm'][k];S=np.load(f'smp/{key}.npy');T,P,D,q=S[:,0],S[:,1],np.exp(S[:,2]),S[:,3];half=np.median(D*(1+q)/2);full=np.median(D);dep=np.array(r['dep'],float)
        c=C.get(str(i),{});sec=sorted({int(x[4]) for x in r['C']});kn=KN.get(str(i),'')
        st.append(dict(gaia_dr4=i,ra=f'{ra:.6f}',dec=f'{dec:.6f}',G=f'{G:.2f}',eclipse=r['j'],grade=gr,period_d=f'{np.median(P):.5f}',period_err=f'{np.std(P):.5f}',gaia_period_d=f"{o['period'][k]:.3f}",gaia_period_err=f"{o['period_error'][k]:.3f}",eccentricity=f"{o['eccentricity'][k]:.3f}",mid_bjd_tdb=f'{np.median(T)+2400000.5:.4f}',mid_err_d=f'{np.std(T):.4f}',length_h=f'{24*full:.1f}',depth_g_pct=f'{pct(dep[0]):.0f}',depth_r_pct=f'{pct(dep[1]):.0f}',orbits_in_ztf=r['orbZ'],eclipses_in_tess=r['nT'],tess_sectors=' '.join(map(str,sec)),seen_before_by=kn))
        n0=np.floor((a-np.median(T))/np.median(P))-1
        for n in np.arange(n0,n0+np.ceil((b-a)/np.median(P))+4):
            x=T+n*P;m=np.median(x);t=ut(m,ra,dec)[0]
            if not a<=t<b: continue
            s=(np.percentile(x,84.13)-np.percentile(x,15.87))/2;w=2*s+full/2
            ev.append(dict(gaia_dr4=i,ra=f'{ra:.6f}',dec=f'{dec:.6f}',G=f'{G:.2f}',eclipse=r['j'],grade=gr,mid_ut=Time(t,format='mjd',scale='utc').strftime('%Y-%m-%d %H:%M'),mid_mjd_utc=f'{t:.4f}',err_d=f'{s:.4f}',window_start_mjd=f'{t-w:.4f}',window_end_mjd=f'{t+w:.4f}',length_h=f'{24*full:.1f}',half_depth_length_d=f'{half:.4f}',depth_g_mag=f'{dep[0]:.3f}',depth_r_mag=f'{dep[1]:.3f}',depth_i_mag=f'{dep[2]:.3f}',period_d=f'{np.median(P):.5f}',random_date_chance=f'{min(1,half/np.median(P)):.5f}',seen_before_by=kn))
    st.sort(key=lambda r:float(r['ra']));ev.sort(key=lambda r:float(r['mid_mjd_utc']));os.makedirs(out,exist_ok=True)
    for n,L in(('stars.csv',st),('forecast.csv',ev)):
        with open(f'{out}/{n}','w',newline='',encoding='utf8') as h: w=csv.DictWriter(h,list(L[0]));w.writeheader();w.writerows(L)
        print(n,len(L))
if __name__=='__main__': main(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]))
