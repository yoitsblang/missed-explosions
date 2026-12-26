import json,sys,urllib.request,math,numpy as np; import irplot as P
from dgcol import ratio
J=json.load(open('../../judged.json')); D=json.load(open('../../dust.json')); yr=lambda t:2018+(np.asarray(t)-58119)/365.25; mj=lambda y:58119+(y-2018)*365.25
S={'ZTF23aacuzmi':(2022.9,[(2023.0,2023.3),(2023.4,2023.9),(2024.05,2024.35),(2024.4,2024.8),(2025.0,2025.9)]),'ZTF23aabljkg':(2022.6,[(2023.0,2023.35),(2023.35,2023.8),(2024.0,2024.8),(2025.0,2025.8)]),'ZTF22acaigpl':(2022.0,[(2022.8,2023.0),(2023.0,2023.2),(2023.2,2023.6),(2024.0,2024.8)]),'ZTF22aaylobi':(2022.1,[(2022.4,2022.7),(2022.7,2022.95),(2023.1,2023.6)]),'ZTF23abkgkae':(2022.6,[(2023.0,2023.5),(2023.6,2024.1),(2024.1,2024.6),(2024.9,2025.6)]),'ZTF23aaxsejp':(2022.0,[(2022.5,2022.9),(2023.5,2023.8),(2023.8,2024.1),(2024.4,2024.8)])}
for o,(q0,W) in S.items():
    f=10**(.4*.9*(D.get(o) or 0)); Z=P.ztf(o,12,lambda t:yr(t)<q0); N=json.load(open(f'../echo/v/{o}.json')); n=np.array([((x[0]+x[1])/2 if x[1]>5e4 else x[0],x[3],x[4],x[5],x[6]) for x in N if x[2]>4 and x[3] and x[5]],float); p=yr(n[:,0])<q0; b1,b2=np.median(n[p,1]),np.median(n[p,3]); print('##',o,'E(B-V)',D.get(o),'z',round(J[o]['z'],2),'W1 before %.0f±%.0f W2 %.0f±%.0f W1-W2 %.2f'%(b1,n[p,1].std(),b2,n[p,3].std(),2.5*np.log10(b2/171.79/(b1/309.54))),'after',[(round(float(yr(a[0])),1),round(a[1]/b1,2),round(a[3]/b2,2)) for a in n[~p]])
    for b in 'gr':
        v=Z[b][0]; w=v[(yr(v[:,0])<q0)&(v[:,3]>1)]; print('  before',b,'scatter %.1f typical err %.1f'%(1.48*np.median(abs(w[:,1]-np.median(w[:,1]))),np.median(w[:,2])),end=' ')
    print()
    for a,c in W:
        L={b:(lambda q:(round(float(np.average(q[:,1],weights=q[:,2]**-2.)),1),round(float(q[:,1].max()),1),len(q)) if len(q) else None)(Z[b][0][(yr(Z[b][0][:,0])>a)&(yr(Z[b][0][:,0])<c)&(Z[b][0][:,3]>1)]) for b in 'gr'}; print('  ',a,c,L,'g/r',ratio(Z,mj(a),mj(c),f))
    d=json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.alerce.online/ztf/v1/objects/{o}/detections',headers={'User-Agent':'research script'}),timeout=60)); ra0,de0=J[o]['ra'],J[o]['dec']; 
    for a,c in W:
        q=[((x['ra']-ra0)*3600*math.cos(math.radians(de0)),(x['dec']-de0)*3600,10**(-.4*x['magpsf']),x['isdiffpos']) for x in d if a<yr(x['mjd'])<c]
        if q: q=np.array([(x,y,w,int(str(s) in('1','t'))) for x,y,w,s in q],float); print('   place',a,c,len(q),'pos',int(q[:,3].sum()),np.average(q[:,:2],axis=0,weights=q[:,2]).round(2),'±',(np.hypot(*q[:,:2].std(0))/math.sqrt(len(q))).round(2))
