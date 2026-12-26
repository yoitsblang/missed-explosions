# the same measurements for every candidate: first light, brightest, time above half, colour temperature, true brightness.  -> table.json
import json,math,numpy as np,ser; from props import bb,DL
Z=json.load(open('zlist.json')); T={}
yr=lambda t:2018+(t-58119)/365.25
def one(o):
    R,s=ser.get(o,10); g=R['g']; r=R['r']; d=Z[o]; lim=max(3,np.percentile(g[:,2],75)*1.5); G=g[g[:,2]<lim]; w=np.array([np.average(G[max(0,i-1):i+2,1],weights=G[max(0,i-1):i+2,2]**-2.) if (G[min(len(G)-1,i+1),0]-G[max(0,i-1),0])<60 else G[i,1] for i in range(len(G))]); i=int(w.argmax()); tp,pk=G[i,0],w[i]
    up=[k for k in range(i) if w[k]<pk/2]; dn=[k for k in range(i,len(G)) if w[k]<pk/2]; a=G[up[-1],0] if up else None; b=G[dn[0],0] if dn else None; out=dict(src=s,tp=round(tp),peak=round(pk,1),mag=round(23.9-2.5*math.log10(pk),2),year=round(yr(tp),2),half0=a and round(yr(a),2),half1=b and round(yr(b),2),half=(round(b-a) if a and b else None))
    # late light: years after peak
    for n,x,y in(('+1y',300,500),('+2y',600,900),('+3y',950,1300)):
        q=g[(g[:,0]>tp+x)&(g[:,0]<tp+y)]
        if len(q)>2: ww=q[:,2]**-2.; out[n]=f"{(q[:,1]*ww).sum()/ww.sum()/pk:.2f}±{max(ww.sum()**-.5,1)/pk:.2f}"
    if d.get('z'): out['M']=round(out['mag']-5*math.log10(DL(d['z'])/3.0857e19)+2.5*math.log10(1+d['z']),1)
    for n,x,y in(('T peak',-25,25),('T later',60,200),('T late',200,500)):
        Q={}
        for f in R:
            q=R[f]; q=q[(q[:,0]>tp+x)&(q[:,0]<tp+y)&(q[:,2]<lim*1.5)]
            if len(q)>1: ww=q[:,2]**-2.; Q[f]=((q[:,1]*ww).sum()/ww.sum(),ww.sum()**-.5)
        if 'g' in Q and 'r' in Q and min(Q['g'][0]/Q['g'][1],Q['r'][0]/Q['r'][1])>4:
            Q={f:v for f,v in Q.items() if f!='i'}; e=math.hypot(Q['g'][1]/Q['g'][0],Q['r'][1]/Q['r'][0],.03); rr=Q['g'][0]/Q['r'][0]; out[n+' g/r']=f'{rr:.2f}±{rr*e:.2f}'
            if d.get('z'): t=bb(Q,d['z'],0,DL(d['z'])); out[n]=f'{t[0]:.0f} ({t[1]:.0f}-{t[2]:.0f}) L {t[3]:.1e}'
    return out
for o in Z:
    try: T[o]=one(o); print(o,Z[o],T[o])
    except Exception as e: print(o,repr(e))
json.dump(T,open('table.json','w'),indent=0)
