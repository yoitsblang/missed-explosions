# nebula search in DECaPS2, l 240-346, 5<|b|<10.2, patches of 0.5 deg, resumable. python nscan.py -> scan/neb5.csv, scan/neb5.done
import os,sys,math,time,csv,numpy as np; from neb5 import find,gas; from neb import patch; from look2g import eq
from look1g import gal
os.makedirs('scan',exist_ok=True); P=[]
for i in range(int((-20+80)/.5)):
    dec=-79.75+.5*i; w=.5/math.cos(math.radians(dec)); 
    for j in range(int(360/w)+1):
        a=(j+.5)*w
        if a>=360: continue
        l,b=gal(a,dec)
        if 240<=l<=346 and 5<=abs(b)<=10.2: P.append((l,round(a,4),round(dec,2)))
P.sort(key=lambda t:(int((t[0]+40)%360//4)*0+int(t[0]//4),t[2],t[1])); done=set(open('scan/neb5.done').read().split()) if os.path.exists('scan/neb5.done') else set(); T=[p for p in P if f'{p[1]},{p[2]}' not in done]; print(len(P),'patches,',len(T),'to do',flush=True)
H='ra dec z band R amp lo ho sc hal ca cb fl dR dG dB pk'.split(); new=not os.path.exists('scan/neb5.csv'); F=open('scan/neb5.csv','a',newline=''); W=csv.DictWriter(F,H,extrasaction='ignore'); 
if new: W.writeheader()
D=open('scan/neb5.done','a'); t0=time.time(); n=0; k=0
for l,a,dec in T:
    try: c,m,r,d=patch(a,dec); L=find(c,m,r,d) if m.mean()>.2 else []
    except Exception as e: print('fault',a,dec,str(e)[:80],flush=True); continue
    G=[z for z in L if z['lo']>.3 and z['ho']<.5 and z['sc']<1.6 and z['hal']<16]; W.writerows(G); F.flush(); D.write(f'{a},{dec}\n'); D.flush(); n+=1; k+=sum(gas(z) for z in G)
    if n%100==0: print(time.strftime('%H:%M'),n,'of',len(T),'l %.0f'%l,k,'spots',round((time.time()-t0)/n,2),'s/patch',flush=True)
print('END',n,k)
