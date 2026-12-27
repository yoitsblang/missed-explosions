import csv,numpy as np,subprocess,json,sys
P='../../../'
def second(a,b):
    """forecast rows of second_witness for another span of time; made by the astropy python because of the clocks"""
    subprocess.run(['../venv/Scripts/python.exe','-W','ignore','pubfc.py',str(a),str(b)],check=True);return list(csv.DictReader(open('blind/second.csv')))
if __name__=='__main__':
    sys.path.insert(0,'..');from pub import ut;from astropy.time import Time
    a,b=float(sys.argv[1]),float(sys.argv[2]);O=[]
    for r in csv.DictReader(open(P+'second_witness/second_witness.csv')):
        if r['remark'] or r['second_solution']: continue
        T=float(r['tess_mid_bjd'])-2400000.5;Q=float(r['new_period_d']);s=float(r['new_period_err']);D=float(r['length_h'])/24;dm=-2.5*np.log10(1-float(r['depth_pct'])/100)
        for m in range(int(np.floor((a-T)/Q)),int(np.ceil((b-T)/Q))+1):
            t=ut(T+m*Q,float(r['ra']),float(r['dec']))[0]
            if not a<=t<b: continue
            e=float(np.hypot(m*s,.01));w=2*e+D/2;O.append(dict(gaia_dr4=r['gaia_dr4'],eclipse=1,mid_ut=Time(t,format='mjd').strftime('%Y-%m-%d %H:%M'),mid_mjd_utc=t,err_d=e,window_start_mjd=t-w,window_end_mjd=t+w,length_h=24*D,half_depth_length_d=.7*D,depth_g_mag=dm,depth_r_mag=dm,random_date_chance=.7*D/Q,tic=r['tic']))
    w=csv.DictWriter(open('blind/second.csv','w',newline=''),list(O[0]));w.writeheader();w.writerows(O);print(len(O),'second_witness eclipses')
