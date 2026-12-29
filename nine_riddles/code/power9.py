import json,math,urllib.request,urllib.parse,numpy as np
from scipy.integrate import quad
N={'J0304-6020':(46.1515,-60.3482,.777,'firm'),'J2331-0836':(352.8658,-8.6121,.648,'firm'),'J2309-1512':(347.4918,-15.2019,.541,'firm'),'J1040+6711':(160.1677,67.1917,.716,'firm'),'J0712+3142':(108.2353,31.7060,2.345,'firm'),'J1418+6702':(214.6939,67.0424,1.80,'open'),'J2330+3937':(352.6161,39.6210,1.78,'open'),'J1728+0916':(262.2476,9.2697,1.07,'open'),'J0219+4828':(34.9536,48.4683,None,'open')}
def cos(z): h=70;c=299792.458; d=c/h*quad(lambda q:1/math.sqrt(.3*(1+q)**3+.7),0,z)[0]; t=977.8/h*quad(lambda q:1/((1+q)*math.sqrt(.3*(1+q)**3+.7)),0,z)[0]; return d*(1+z),t
O={}
for n,(a,d,z,k) in N.items():
    u='https://vizier.idia.ac.za/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':'II/328/allwise','-c':f'{a} {d}','-c.rs':3,'-out':'W1mag,W2mag,W3mag,W4mag,Kmag,ccf'}); t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read().decode(); L=[l.split('\t') for l in t.splitlines() if l and l[0]!='#']; w=dict(zip(L[0],[x.strip() for x in L[3]])) if len(L)>3 else {}
    r=dict(w=w,k=k,z=z)
    if z:
        dl,lt=cos(z); S=np.array([l[:3] for l in json.load(open(f'TOOLS/lens/spx/brc_{n}.json'))],float); lam=.51*(1+z); i=abs(np.log(S[:,0]/lam))<.06; F={3.4:309.54*10**(-.4*float(w['W1mag'])),4.6:171.79*10**(-.4*float(w['W2mag'])),12:31.67*10**(-.4*float(w['W3mag'])),22:8.363*10**(-.4*float(w['W4mag']))} if w.get('W4mag') else {}
        f=np.median(S[i,1])*1e-29 if i.sum()>2 else np.nan; Dl=dl*3.0857e24; L51=4*math.pi*Dl**2*f/1e0*1e0*(2.998e14/lam)*1.0; x=6*(1+z); fs=sorted(F); f6=np.exp(np.interp(np.log(x),np.log(fs),[math.log(F[q]) for q in fs]))*1e-23; L6=4*math.pi*Dl**2*f6*(2.998e14/x); r.update(dl=dl,lt=lt,L5100=math.log10(L51),n=int(i.sum()),L6=math.log10(L6),Lbol=math.log10(L51*9.26))
    O[n]=r; print(n,{q:(round(v,2) if isinstance(v,float) else v) for q,v in r.items()},flush=True)
json.dump(O,open('power9.json','w'))
