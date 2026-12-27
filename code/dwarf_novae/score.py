# strict: outbursts that rise or fall by >=1 mag in one colour within 40 days, blue, at least two of them
import json,numpy as np
C=json.load(open('clc.json')); K=json.load(open('known.json')); O=[]
for o,v in C.items():
    if not v or not v.get('det'): continue
    d=sorted(v['det'],key=lambda x:x[0]); p=[x for x in d if x[4]>0 and x[3]<.3]; neg=sum(x[4]<0 for x in d); ep=[]
    for x in p:
        if ep and x[0]-ep[-1][-1][0]<12: ep[-1].append(x)
        else: ep.append([x])
    ob=[]
    for e in ep:
        if e[-1][0]-e[0][0]>40: continue
        for b in(1,2,3):
            z=[(x[0],x[2]) for x in e if x[1]==b]
            if len({int(a) for a,_ in z})<2: continue
            r=max(m for _,m in z)-min(m for _,m in z)
            # smooth: brightest point then falling: rank correlation after the maximum
            i=min(range(len(z)),key=lambda i:z[i][1]); 
            if r>=1: ob.append((round(z[i][0],1),b,round(z[i][1],2),round(r,2),round(e[-1][0]-e[0][0],1))); break
    gr=[]
    for x in p:
        if x[1]==1:
            q=[y for y in p if y[1]==2 and abs(y[0]-x[0])<.6]
            if q: gr.append((x[2],x[2]-min(q,key=lambda y:abs(y[0]-x[0]))[2]))
    # colour when bright
    g=round(float(np.median([c for m,c in sorted(gr)[:max(3,len(gr)//2)]])),2) if gr else None
    # does it jump by >1 mag inside one night (flares, RR Lyrae, dippers)?
    jump=0
    for b in(1,2):
        z=[(x[0],x[2]) for x in p if x[1]==b]
        jump+=sum(abs(z[i+1][1]-z[i][1])>.7 for i in range(len(z)-1) if z[i+1][0]-z[i][0]<.3)
    tot=sum(e[-1][0]-e[0][0]+1 for e in ep); lng=max((e[-1][0]-e[0][0] for e in ep),default=0)
    ra=float(np.median([x[7] for x in d])); de=float(np.median([x[8] for x in d]))
    O.append(dict(o=o,n=len(d),neg=neg,ep=len(ep),ob=ob,nob=len(ob),pk=round(min((x[2] for x in p),default=99),2),amp=max((a[3] for a in ob),default=0),gr=g,ngr=len(gr),jump=jump,long=round(lng,1),tot=round(tot),ra=ra,dec=de,b=round(float(np.degrees(np.arcsin(np.sin(np.radians(de))*np.sin(np.radians(27.128))+np.cos(np.radians(de))*np.cos(np.radians(27.128))*np.cos(np.radians(ra-192.859))))),1)))
json.dump(O,open('score.json','w'))
G=[x for x in O if x['nob']>=2 and (x['gr'] is None or x['gr']<.45) and x['neg']<=.25*x['n'] and x['jump']<=.1*x['n'] and x['long']<150]
json.dump(G,open('good.json','w')); print(len(O),'good',len(G)); old={x['o'] for x in json.load(open('pick.json'))}
for x in sorted(G,key=lambda x:-x['nob']): print(x['o'],round(x['ra'],4),round(x['dec'],4),'b',x['b'],'obs',x['nob'],'ep',x['ep'],'pk',x['pk'],'amp',x['amp'],'g-r',x['gr'],x['ngr'],'neg',x['neg'],x['n'],'long',x['long'],'jump',x['jump'],'' if x['o'] in old else 'NEW',K.get(x['o']) if isinstance(K,dict) else '')
