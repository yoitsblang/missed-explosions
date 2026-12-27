# the 11 further stars of E4/E5 -> calculated_eclipses/stars_addition_2.csv, forecast_addition_2.csv. venv
import json,csv,numpy as np
from astropy.time import Time
from pub import ut,pct
from geo import load
OUT='./calculated_eclipses/'
F=json.load(open('e4/final.json')); R=json.load(open('recheck.json')); o=load(); ix={int(i):k for k,i in enumerate(o['id'])}
WHO={542705509111001344:"Sigurdsson (Starbuster list)",1704665205455062400:"Snowstar38 (one eclipse)",4314937317737007872:"Snowstar38 (one eclipse); unvetted in Kostov and others 2025"}
SEC={}; st=[]; ev=[]; a,b=61402.5,62136.
for key,r in F.items():
    i=r['id']
    if i in(1994228327145665280,1643654267301464320): continue
    k=ix[i]; ra,dec,G=float(o['ra'][k]),float(o['dec'][k]),float(o['gm'][k]); S=np.load(f'e4/smp_{key}.npy'); T,P,D,q=S[:,0],S[:,1],np.exp(S[:,2]),S[:,3]; full=np.median(D); half=np.median(D*(1+q)/2); dep=np.array(r['dep'],float); gr='A' if r['orbZ']>=3 or (r['orbZ']>=2 and r['nT']) else 'B' if r['orbZ']>=2 else 'C'
    st.append(dict(gaia_dr4=i,tic=min(R[str(i)]['tic'],key=lambda t:(t[1]!=str(i),float(t[2] or 99)))[0],ra=f'{ra:.6f}',dec=f'{dec:.6f}',G=f'{G:.2f}',eclipse=r['j'],grade=gr,rounds_in_ZTF=r['orbZ'],eclipses_in_TESS=r['nT'],TESS_middle_mjd='; '.join(f'{c[0]:.3f}' for c in r['C']),TESS_sector='; '.join(str(int(c[4])) for c in r['C']),period_d=f'{np.median(P):.4f}',period_err=f'{np.std(P):.4f}',gaia_period_d=f"{o['period'][k]:.3f}",gaia_period_err=f"{o['period_error'][k]:.3f}",mid_bjd_tdb=f'{np.median(T)+2400000.5:.4f}',length_h=f'{24*full:.1f}',depth_g_pct=f'{pct(dep[0]):.0f}',depth_r_pct=f'{pct(dep[1]):.0f}',seen_before_by=WHO.get(i,'')))
    n0=np.floor((a-np.median(T))/np.median(P))-1
    for n in np.arange(n0,n0+np.ceil((b-a)/np.median(P))+4):
        x=T+n*P; t=ut(np.median(x),ra,dec)[0]
        if not a<=t<b: continue
        s=(np.percentile(x,84.13)-np.percentile(x,15.87))/2; w=2*s+full/2
        ev.append(dict(gaia_dr4=i,ra=f'{ra:.6f}',dec=f'{dec:.6f}',G=f'{G:.2f}',eclipse=r['j'],grade=gr,mid_ut=Time(t,format='mjd',scale='utc').strftime('%Y-%m-%d %H:%M'),mid_mjd_utc=f'{t:.4f}',err_d=f'{s:.4f}',window_start_mjd=f'{t-w:.4f}',window_end_mjd=f'{t+w:.4f}',length_h=f'{24*full:.1f}',half_depth_length_d=f'{half:.4f}',depth_g_mag=f'{dep[0]:.3f}',depth_r_mag=f'{dep[1]:.3f}',depth_i_mag=f'{dep[2]:.3f}',period_d=f'{np.median(P):.5f}',seen_before_by=WHO.get(i,'')))
st.sort(key=lambda r:float(r['ra'])); ev.sort(key=lambda r:float(r['mid_mjd_utc']))
for n,L in(('stars_addition_2.csv',st),('forecast_addition_2.csv',ev)):
    with open(OUT+n,'w',newline='',encoding='utf8') as h: w=csv.DictWriter(h,list(L[0])); w.writeheader(); w.writerows(L)
    print(n,len(L))
for r in st: print(r['gaia_dr4'],r['tic'],r['G'],r['grade'],r['rounds_in_ZTF'],r['eclipses_in_TESS'],r['TESS_sector'],r['period_d'],r['period_err'],r['length_h'],r['depth_g_pct'],r['depth_r_pct'])
for r in ev: print(r['mid_ut'],r['gaia_dr4'],r['G'],r['err_d'],r['length_h'],r['depth_g_mag'])
