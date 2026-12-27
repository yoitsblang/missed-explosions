# one-night test: ALeRCE history of the ZTF objects among the asteroid entries, and of a control sample of ZTF entries of the same dates
import json,urllib.request,time,re,random
C=json.load(open('cand_real.json')); M=json.load(open('ent.json')); g=lambda s:re.findall(r'ZTF\d\d[a-z]{7}',s or '')
A=sorted({z for x in C if x['top'] and (x['top'][0]**2+x['top'][1]**2)**.5<2.5 for z in g(x['inn'])}); random.seed(1); B=random.sample(sorted({z for m in M if m[2]=='ZTF' for z in g(m[6])}-set(A)),1500); O={}
print(len(A),len(B),flush=True)
for L in(A,B):
    for i in range(0,len(L),50):
        q='&'.join('oid='+o for o in L[i:i+50])
        for k in range(4):
            try: j=json.load(urllib.request.urlopen(urllib.request.Request('https://api.alerce.online/ztf/v1/objects/?page_size=100&count=false&'+q,headers={'User-Agent':'research script'}),timeout=90)); break
            except Exception as e: j=None; time.sleep(4)
        for x in (j or {'items':[]})['items']: O[x['oid']]=(x['ndet'],x['firstmjd'],x['lastmjd'],x['meanra'],x['meandec'])
    print(len(O),flush=True)
json.dump(dict(A=A,B=B,O=O),open('zdet.json','w'))
import numpy as np
for n,L in(('asteroid entries',A),('other entries',B)):
    d=np.array([O[o][2]-O[o][1] for o in L if o in O]); nd=np.array([O[o][0] for o in L if o in O]); print(n,len(L),'found',len(d),'one night only',int((d<.5).sum()),'median detections',np.median(nd),'>5 nights span',int((d>5).sum()))
