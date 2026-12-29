# names, known list of 2020, flags of the 132 winds -> winds.json, winds.csv
import json,re,numpy as np,fitz
from w1 import S,DD
def nm(ra,de):
    h=ra/15; H=int(h); m=(h-H)*60; Mi=int(m); s=int((m-Mi)*60*100)/100; sg='+' if de>=0 else '-'; a=abs(de); d=int(a); n=(a-d)*60; N=int(n); t=int((n-N)*60*10)/10; return f'J{H:02d}{Mi:02d}{s:05.2f}{sg}{d:02d}{N:02d}{t:04.1f}'
t=re.sub(r'\s+',' ','\n'.join(p.get_text() for p in fitz.open('lit/rh20.pdf'))); K=sorted({(a,b.replace('−','-').replace('–','-'),c) for a,b,c in re.findall(r'J(\d{6}\.\d\d)([+−–-])(\d{6}\.\d)',t)})
kp=[((int(a[:2])+int(a[2:4])/60+float(a[4:])/3600)*15,(1 if b=='+' else -1)*(int(c[:2])+int(c[2:4])/60+float(c[4:])/3600),'J'+a+b+c) for a,b,c in K]; print('names in the 2020 paper',len(kp))
ins=[k for k in kp if (np.hypot((DD['TARGET_RA']-k[0])*np.cos(np.radians(k[1])),DD['TARGET_DEC']-k[1])<2/3600).any()]; print('of them among our 19,321 pairs',len(ins),[k[2] for k in ins])
W=[]
for s in json.load(open('sure.json')):
    i=s['i']; ra,de=float(DD['TARGET_RA'][i]),float(DD['TARGET_DEC'][i]); kn=[k[2] for k in kp if np.hypot((k[0]-ra)*np.cos(np.radians(de)),k[1]-de)<2/3600]
    W.append(dict(s,name=nm(ra,de),ra=ra,de=de,z=float(DD['Z'][i]),bal=float(S[i,7]),sn=float(S[i,6]),mjd=float(S[i,4]),r=float(DD['FLUX_R'][i]),known=kn))
W.sort(key=lambda w:-w['b']); json.dump(W,open('winds.json','w'))
print(len(W),'winds; in the 2020 list:',[(w['name'],round(w['b'],3)) for w in W if w['known']]); print('no wind flag (BAL_PROB<.5):',sum(w['bal']<.5 for w in W),' all quasars',len({w['i'] for w in W}))
for w in W[:12]: print(w['name'],round(w['z'],3),round(w['b'],3),w['score'],w['q'],w['bal'],round(22.5-2.5*np.log10(w['r']),2))
