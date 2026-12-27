# repeated blue outbursts among the 1,478 that neither VSX nor Milliquas has
import json,numpy as np,sys; sys.path.insert(0,'../holes')
C=json.load(open('clc.json')); L=json.load(open('cvlist.json')); K=json.load(open('known.json')); O=[]
for o,v in C.items():
    if not v or not v.get('det'): continue
    d=sorted(v['det'],key=lambda x:x[0]); p=[x for x in d if x[4]>0]; 

    neg=len(d)-len(p); ep=[]
    for x in p:
        if ep and x[0]-ep[-1][-1][0]<12: ep[-1].append(x)
        else: ep.append([x])
    good=[e for e in ep if len({int(x[0]) for x in e})>=2]; short=[e for e in good if e[-1][0]-e[0][0]<45]; gr=[]
    for x in p:
        if x[1]==1:
            q=[y for y in p if y[1]==2 and abs(y[0]-x[0])<.6]
            if q: gr.append(x[2]-min(q,key=lambda y:abs(y[0]-x[0]))[2])
    tot=sum(e[-1][0]-e[0][0]+1 for e in ep); nights=len({int(x[0]) for x in p})
    O.append(dict(o=o,n=len(d),nights=nights,neg=neg,ep=len(ep),good=len(good),short=len(short),long=round(max((e[-1][0]-e[0][0] for e in ep),default=0),1),tot=round(tot),pk=min((x[2] for x in p),default=99),gr=round(float(np.median(gr)),2) if gr else None,ngr=len(gr),ra=float(np.median([x[7] for x in d])),dec=float(np.median([x[8] for x in d])),known=K.get(o) if isinstance(K,dict) else o in K))
json.dump(O,open('ob.json','w'))
S=[x for x in O if x['short']>=2 and x['neg']<=.1*x['n'] and x['tot']<350 and x['long']<60 and (x['gr'] is None or x['gr']<.45)]
print(len(O),'pass',len(S),'with colour',sum(x['gr'] is not None for x in S),'known',sum(bool(x['known']) for x in S)); json.dump(S,open('pick.json','w'))
b=np.abs([np.degrees(np.arcsin(np.sin(np.radians(x['dec']))*np.sin(np.radians(27.128))+np.cos(np.radians(x['dec']))*np.cos(np.radians(27.128))*np.cos(np.radians(x['ra']-192.859)))) for x in S]); print('gal lat',np.histogram(b,[0,5,10,20,30,90])[0]); print('peak',np.histogram([x['pk'] for x in S],[0,15,16,17,18,19,20,22])[0])
for x in sorted(S,key=lambda x:-x['short'])[:60]: print(x['o'],round(x['ra'],4),round(x['dec'],4),'ep',x['ep'],'short',x['short'],'long',x['long'],'nights',x['nights'],'neg',x['neg'],'pk',round(x['pk'],2),'g-r',x['gr'],x['ngr'],x['known'])
