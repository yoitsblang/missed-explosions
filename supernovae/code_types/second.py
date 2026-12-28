# second check: the galaxies' measured redshifts against the redshift from the Gaia spectra of the supernova. Only NED values with a spectroscopic (S) flag. Chance level by shuffling
import json,random,statistics as st
O={o['name']:o for o in json.load(open('v3/ours3.json')) if o['ok']}; Z=json.load(open('v3/zref.json')); H=json.load(open('v3/host.json'))
S={}; P={}
for n,g,r in Z:
    if n in('S166','S171'): continue   # nearest galaxy with a redshift is another one (16.7 and 23 arcsec away), decided from the list of galaxies, not from the result
    if isinstance(r,str) or r.get('Value') is None: print('no value',n,g); continue
    (P if r['QualityFlag'].startswith('P') else S)[n]=(g,r['Value'],r['RefCode'])
print('spectroscopic',len(S),'photometric',len(P))
d=[(O[n]['z']-S[n][1]) for n in S]; print('within 0.02:',sum(abs(x)<=.02 for x in d),'within 0.01:',sum(abs(x)<=.01 for x in d),'median abs',st.median(map(abs,d)),'rms %.4f'%(sum(x*x for x in d)/len(d))**.5,'max',max(map(abs,d)))
random.seed(1); a=[O[n]['z'] for n in S]; b=[S[n][1] for n in S]; r0=(sum(x*x for x in d)/len(d))**.5; N=200000; k=k2=0; m=[]
for _ in range(N):
    random.shuffle(b); q=[x-y for x,y in zip(a,b)]; r=(sum(x*x for x in q)/len(q))**.5; m.append(r); k+=r<=r0; k2+=sum(abs(x)<=.01 for x in q)>=sum(abs(x)<=.01 for x in d)
print('shuffled: rms median %.4f min %.4f | as good by luck: %d of %d (rms), %d (within 0.01)'%(st.median(m),min(m),k,N,k2))
print('photometric:',[(n,O[n]['z'],round(P[n][1],3)) for n in P])
json.dump(dict(S=S,P=P),open('v3/second.json','w'))
