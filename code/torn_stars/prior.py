import json,math,csv
P='../../unrep/'; O=json.load(open('off.json')); AN=json.load(open(P+'anil.json')); VV=json.load(open(P+'lancel.json')); G=None
import glob
for o,v in O.items():
    if o.startswith('test'): continue
    a,d=v['ra'],v['dec']; c=math.cos(math.radians(d)); near=lambda x,y:math.hypot((x-a)*c,y-d)*3600
    x=[(n,round(near(float(r['RA']),float(r['DEC'])),1),r.get('SN_prob_PRF','')[:4],r.get('TDE_prob_PRF','')[:4],r.get('AGN_prob_PRF','')[:4]) for n,r in AN.items() if near(float(r['RA']),float(r['DEC']))<3]
    y=[(q[2],q[3]) for q in VV if near(q[0],q[1])<3]
    print(o,'ANIL',x,'VV',y)
