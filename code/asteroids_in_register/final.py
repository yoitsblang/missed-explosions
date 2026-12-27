# final list: best asteroid per entry, how fast it moved, how many nights the ZTF object has -> final.json
import json,re,numpy as np,collections
import ana; from ana import M,Z
C=json.load(open('cand_real.json'))+json.load(open('cand_rest.json')); D=json.load(open('zdet.json'))['O']; T={r[0]:r for r in json.load(open('two.json'))}
B={}
for x in C:
    t=x['top']
    if not t: continue
    s=float(np.hypot(t[0],t[1])); dm=x['mag']-x['V']+.15
    lim=2.0
    if s<lim and (abs(dm)<1.2 or (x['src'] in('DESIRT','DESGW','DECam-GROWTH','WFST','GW-MMADS') and abs(dm)<1.8)):
        if x['n'] not in B or s<B[x['n']]['s']: x['s']=round(s,2); B[x['n']]=x
F=list(B.values()); L=[x for x in C if x['top'] and np.hypot(*x['top'][:2])<2.0 and x['n'] not in B]
print('final',len(F)); print('close but brightness off',[(x['name'],x['typ'],x['src'],x['rock'],x['mag'],x['V'],x['top'][:2]) for x in L])
# motion on the sky per hour from two positions: use hits velocity (geocentric) minus Earth's velocity
import sys; sys.path.insert(0,'../../'); import spk
H={}
for tag,g in(('real','ne'),('real','mb'),('rest','rn'),('rest','rm')):
    for r in np.load(f'hits_{g}_{tag}.npy'): H[(int(r[0]),int(r[1]))]=(r[2],r[6:9])
for x in F:
    dl,v=H[(x['n'],x['k'])]; jd=Z[x['n'],0]; ve=(spk.pl(jd+.5)[0][3]-spk.pl(jd-.5)[0][3]); a,d=np.radians(Z[x['n'],1:3]); e=np.array([-np.sin(a),np.cos(a),0]); b=np.array([-np.sin(d)*np.cos(a),-np.sin(d)*np.sin(a),np.cos(d)]); w=v-ve
    x['rate']=round(float(np.hypot(w@e,w@b)/dl*206265/24),2)
    zs=re.findall(r'ZTF\d\d[a-z]{7}',x['inn']); o=[D[z] for z in zs if z in D]; x['span']=round(o[0][2]-o[0][1],1) if o else None; x['nd']=o[0][0] if o else None; x['filed']=M[x['n']][7]; t=T.get(x['name']); x['two']=t[3] if t and len(t[3])>1 and t[4]==0 else None
r=np.array([x['rate'] for x in F]); print('rate "/h pct',np.percentile(r,[5,25,50,75,95]))
for s in('ZTF','ALeRCE','AMPEL','Pan-STARRS','ATLAS','WFST','DESIRT','MASTER'):
    k=[x for x in F if x['rep']==s]; q=np.array([x['rate'] for x in k]); print(s,len(k),'median rate',np.median(q) if len(q) else '','<3"/h',int((q<3).sum()),'single detection',sum(x['nd']==1 for x in k))
Y=collections.Counter(int(x['date'][:4]) for x in F); A=collections.Counter(int(m[4][:4]) for m in M); print('year',[(y,Y[y],A[y],round(1000*Y[y]/A[y],1)) for y in sorted(A) if y>2012])
print('reporter',collections.Counter(x['rep'] for x in F).most_common(20)); print('source',collections.Counter(x['src'] for x in F).most_common(20))
c=collections.Counter(x['rock'] for x in F); print('most often',c.most_common(14)); print('different asteroids',len(c)); print('two',sum(bool(x['two']) for x in F))
e=sorted(F,key=lambda x:x['dl']*-1); print('farthest',[(x['name'],x['rock'],round(x['dl'],1)) for x in e[:40]]); print('nearest',[(x['name'],x['rock'],round(x['dl'],3)) for x in e[-12:]]); print('brightest',[(x['name'],x['rock'],x['mag']) for x in sorted(F,key=lambda x:x['mag'])[:15]])
json.dump(F,open('final.json','w'),default=float)
