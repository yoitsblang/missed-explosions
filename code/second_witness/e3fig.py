# fold of the stars seen again; period errors from the chi-square curve; next dates -> second_witness.csv
import json,sys,csv,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from e3 import *
from pub import ut
from astropy.time import Time
OUT=sys.argv[1];E=json.load(open('e3.json'));R=json.load(open('e3res.json'));V=sorted([(i,r) for i,r in R.items() if r.get('seen')],key=lambda a:-a[1]['S']/max(a[1]['Cmax'],10));K=json.load(open('known.json'));rows=[];ev=[];EYE={'273934002':'doubtful by eye: restless star','99233805':'doubtful by eye: dark points outside the eclipse too','230668688':'three stars: the time of the wide eclipse can wander, no forecast'};LATER={'267572770':'200.49221','310532661':'176.35426'}
INK,SEC,GRID,BL,OR='#191919','#666666','#e6e6e6','#257de0','#f47230';plt.rcParams.update({'font.size':8,'axes.edgecolor':'#bdbdbd','xtick.color':SEC,'ytick.color':SEC,'text.color':INK,'axes.spines.top':False,'axes.spines.right':False})
n=len(V);fig,ax=plt.subplots(-(-n//5),5,figsize=(13,2.15*-(-n//5)),constrained_layout=True);[a.axis('off') for a in ax.flat[n:]]
for a,(i,r) in zip(ax.flat,V):
    X=expo(json.load(open(f'lce3/{i}.json')));T,D,d=r['T'],r['D'],r['d'];w=max(D/2/(np.max(np.abs(X[:,0]-T))/r['Pb']),2e-5)*1.5;Ps=r['Pb']+np.linspace(-w,w,241);G,_=score(X,T,D,d,Ps);L=np.exp((G-G.max())/2);L/=L.sum();P=float((L*Ps).sum());sP=float(np.sqrt((L*(Ps-P)**2).sum()+(D/20/(np.max(np.abs(X[:,0]-T))/r['Pb']))**2));t=X[:,0]-T;x=24*(t-P*np.round(t/P));W=max(24*D*1.4,8)
    for f,c in((0,BL),(1,OR)): k=(X[:,3]==f)&(np.abs(x)<W);a.plot(x[k],100*10**(-.4*X[k,1]),'o',ms=4.5,mfc=c,mec='white',mew=.6)
    u=np.linspace(-W,W,300);a.plot(u,100*(1-d*trap(u/24,D)),color='#8a8a8a',lw=1.2,zorder=0);a.set_title(f'TIC {r["tic"]}  {P:.2f} d',loc='left',fontsize=8);a.grid(axis='y',color=GRID,lw=.7);a.tick_params(length=0);a.set_ylim(min(100*(1-1.35*d),96)-2,104)
    o=E['O'][i][0];ra,de=float(o['ra']),float(o['dec']);nx=[];m=int(np.ceil((61406-T)/P))
    while T+m*P<62137 and len(nx)<3: nx.append((Time(ut(T+m*P,ra,de)[0],format='mjd').strftime('%Y-%m-%d %H:%M'),round(float(np.hypot(m*sP,.01)),3)));m+=1
    full=D;half=.7*D;dm=-2.5*np.log10(1-d);mm=int(np.ceil((61402-T)/P))
    while T+mm*P<62137:
        tm=ut(T+mm*P,ra,de)[0];se=float(np.hypot(mm*sP,.01));ww=2*se+full/2;mm+=1
        if r['tic'] in EYE or r['alt'] or tm<61403: continue
        ev.append(dict(gaia_dr4=i,ra=f'{ra:.6f}',dec=f'{de:.6f}',G=f"{float(o['phot_g_mean_mag']):.2f}",eclipse=1,mid_ut=Time(tm,format='mjd').strftime('%Y-%m-%d %H:%M'),mid_mjd_utc=f'{tm:.4f}',err_d=f'{se:.4f}',window_start_mjd=f'{tm-ww:.4f}',window_end_mjd=f'{tm+ww:.4f}',length_h=f'{24*full:.1f}',half_depth_length_d=f'{half:.4f}',depth_g_mag=f'{dm:.3f}',depth_r_mag=f'{dm:.3f}',depth_i_mag=f'{dm:.3f}',period_d=f'{P:.5f}',random_date_chance=f'{half/P:.5f}',tic=r['tic']))
    rows.append(dict(gaia_dr4=i,tic=r['tic'],ra=f'{ra:.6f}',dec=f'{de:.6f}',G=f"{float(o['phot_g_mean_mag']):.2f}",group={1:'one eclipse',2:'held'}[r['g']],tess_mid_bjd=f'{T+2400000.5:.4f}',depth_pct=f'{100*d:.1f}',length_h=f'{24*D:.1f}',gaia_period_d=f"{r['P']:.3f}",gaia_period_err=f"{r['sP']:.3f}",new_period_d=f'{P:.5f}',new_period_err=f'{sP:.5f}',score=f"{r['S']:.0f}",best_wrong_date_score=f"{r['Cmax']:.0f}",ztf_nights_dark=len(r['nights']),ztf_dark_nights_mjd=' '.join(map(str,r['nights'])),second_solution=f"{r['alt']:.4f}" if r['alt'] else '',next1_ut=nx[0][0] if nx else '',next1_err_d=nx[0][1] if nx else '',next2_ut=nx[1][0] if len(nx)>1 else '',next2_err_d=nx[1][1] if len(nx)>1 else '',later_tess_period_by_snowstar38=LATER.get(r['tic'],''),remark=EYE.get(r['tic'],'')))
fig.supxlabel('Hours from the middle of the eclipse. Grey: the one eclipse seen by TESS (listed length and depth). Blue and orange: ZTF green and red, other rounds',fontsize=9,color=SEC);fig.supylabel('Brightness, % of normal',fontsize=9,color=SEC);fig.savefig(f'{OUT}/second_witness.png',dpi=120)
with open(f'{OUT}/second_witness.csv','w',newline='') as h: w=csv.DictWriter(h,list(rows[0]));w.writeheader();w.writerows(rows)
print(len(rows))
ev.sort(key=lambda a:float(a['mid_mjd_utc']))
with open(f'{OUT}/forecast.csv','w',newline='') as h: w=csv.DictWriter(h,list(ev[0]));w.writeheader();w.writerows(ev)
print(len(ev),'eclipses',[(e['tic'],e['mid_ut'],e['err_d'],e['length_h'],round(100*(1-10**(-.4*float(e['depth_r_mag']))))) for e in ev[:14]])
# stars ZTF watched without a repeat: for every trial period at least two good nights of normal light inside the flat part
z=[]
for i,r in R.items():
    if 'S' not in r or r.get('seen'): continue
    X=expo(json.load(open(f'lce3/{i}.json')));Ps=periods(r['P'],r['sP'],r['T'],X,r['D'])[::3];z.append((r['g'],min(checks(X,r['T'],p,r['D'],r['d'])[2] for p in Ps)>=2,np.mean([checks(X,r['T'],p,r['D'],r['d'])[2]>=2 for p in Ps])))
print('not seen',len(z),'; watched at every allowed period without a repeat:',sum(a[1] for a in z),'; at more than half of the periods:',sum(a[2]>.5 for a in z))
