import json,csv,urllib.parse
from concurrent.futures import ThreadPoolExecutor
import sys; sys.argv=['x','0']
from nedapi import R,D,vot,B
def f(s):
    try: return float(s)
    except: return None
rows=[];multi=[]
for r in R:
    v=D[r['name']]
    zn=float(r['z_new']); zo=float(r['z_published'])
    w=[o for o in v if f(o['Redshift (z)']) is not None]
    w.sort(key=lambda o:float(o['Separation']))
    r['_n']=len(v); r['_o']=w[0] if w else None; r['_all']=v
    if len(w)>1: multi.append((r['name'],[(o['Object Name'],o['Redshift (z)'],o['Separation']) for o in w],zn))
    old=(r['z_NED'].split() or [''])[0]
    new=w[0]['Redshift (z)'] if w else ''
    if (old or new) and (not old or not new or abs(float(old)-float(new))>0.002): print('changed since yesterday',r['name'],old,new)
print('two objects',len(multi)); 
for m in multi: print(m)
A=[r for r in R if r['_o']]
def red(r):
    return r['name'],vot(B+'RedshiftsOfObject?'+urllib.parse.urlencode(dict(TARGET=r['_o']['Object Name'])))
Z={}
with ThreadPoolExecutor(3) as ex:
    for k,v in ex.map(red,A): Z[k]=v
json.dump(Z,open('nedzall.json','w'))
print(len(Z)); print(list(Z.values())[0])
