# for each pair of flares: colour early and late, width, and the place of each flare from the ZTF alerts
import json,zipfile,sys,math,urllib.request,numpy as np
from mtest import read
R={r['o']:r for r in json.load(open('twsel.json'))}; z=zipfile.ZipFile('lit/anil/unknown_sources.zip'); N={n.split('/')[-1][:-4]:n for n in z.namelist() if n.endswith('.csv') and '__MACOSX' not in n}
get=lambda u:json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read())
for o in sys.argv[1:]:
    r=R[o]; H,t,y,e,fl=read(z,N[o]); yr=lambda t:2018+(t-58119)/365.25; print('##',o,round(r['ra'],5),round(r['de'],5),r['tns'],r['p'])
    try: D=[d for d in get(f'https://api.alerce.online/ztf/v1/objects/{o}/detections')]
    except Exception as x: D=[]; print('alerce',repr(x)[:50])
    P=[]
    for f in r['fl']:
        tm=(f[0]-2018)*365.25+58119; B={}
        for b in 'gr':
            m=(fl==b+'.ztf')&np.isfinite(y)&(e>0)&(e<40); q=m&((t<tm-200)|(t>tm+500)); base=np.median(y[q]) if q.sum()>10 else 0; w=m&(abs(t-tm)<250); T,Y,E=t[w],y[w]-base,e[w]; k=np.floor(T/3); B[b]=np.array([(T[k==i].mean(),np.average(Y[k==i],weights=E[k==i]**-2.),(E[k==i]**-2.).sum()**-.5) for i in np.unique(k)]).reshape(-1,3)
        a=np.concatenate([B['g'],B['r']]); g=B['r'][B['r'][:,2]<8]; s=np.array([np.average(g[abs(g[:,0]-x)<8,1],weights=g[abs(g[:,0]-x)<8,2]**-2.) for x in g[:,0]]); i=s.argmax(); tp,pk=g[i,0],s[i]; up=[x for x,v in zip(g[:,0],s) if x<tp and v<pk/2]; dn=[x for x,v in zip(g[:,0],s) if x>tp and v<pk/2]
        c=[]
        for a0,a1 in((-15,-5),(-5,7),(7,20),(20,35),(35,60),(60,100),(100,160)):
            Q=[]
            for b in 'gr':
                v=B[b]; v=v[(v[:,0]>=tp+a0)&(v[:,0]<tp+a1)]
                Q.append((np.average(v[:,1],weights=v[:,2]**-2.),(v[:,2]**-2.).sum()**-.5) if len(v) else None)
            c.append(f"{a0}:{Q[0][0]:.0f}/{Q[1][0]:.0f}={Q[0][0]/Q[1][0]:.2f}±{abs(Q[0][0]/Q[1][0])*math.hypot(Q[0][1]/Q[0][0],Q[1][1]/Q[1][0]):.2f}" if Q[0] and Q[1] and Q[1][0]>3*Q[1][1] else f"{a0}:{Q[0] and round(Q[0][0])}/{Q[1] and round(Q[1][0])}")
        dd=[d for d in D if abs(d['mjd']-tp)<200 and d.get('isdiffpos') in(1,'t','1',True)]; 
        if dd: w=np.array([10**(-.8*(d['magpsf']-18)) for d in dd]); x=sum(d['ra']*q for d,q in zip(dd,w))/w.sum(); v=sum(d['dec']*q for d,q in zip(dd,w))/w.sum(); sc=math.sqrt(sum(((d['ra']-x)*math.cos(math.radians(v))*3600)**2*q+((d['dec']-v)*3600)**2*q for d,q in zip(dd,w))/w.sum())/math.sqrt(max(w.sum()**2/(w*w).sum(),1)); P.append((x,v,sc,len(dd)))
        else: P.append(None)
        print('  peak %.2f r %.0f µJy half-width before %s after %s |'%(yr(tp),pk,up and round(tp-up[-1]),dn and round(dn[0]-tp)),' '.join(c),'| place',P[-1] and (round(3600*(P[-1][0]-r['ra'])*math.cos(math.radians(r['de'])),2),round(3600*(P[-1][1]-r['de']),2),'±%.2f'%P[-1][2],P[-1][3]))
    if len(P)>1 and P[0] and P[1]: print('  apart %.2f±%.2f"'%(3600*math.hypot((P[0][0]-P[1][0])*math.cos(math.radians(r['de'])),P[0][1]-P[1][1]),math.hypot(P[0][2],P[1][2])))
