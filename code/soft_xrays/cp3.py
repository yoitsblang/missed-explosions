# counterparts again, strict: every empty answer of cp2 is asked again until the server really answers -> cp3.json
import json,os,sys; sys.path.insert(0,'../../nova'); from vz import vz,Bad
from concurrent.futures import ThreadPoolExecutor as TP
Q=json.load(open('pre.json')); F='cp3.json'; O=json.load(open(F)) if os.path.exists(F) else {k:v for k,v in json.load(open('cp2.json')).items() if v}
C='IAUName,LS10type,RALdeg,DELdeg,SepLS10ERO,pany,pi,matchflag,Fg,Fr,Fz,FW1,FW2,r0mag,g0mag,z0mag,W10mag,W20mag,g-r,W1-W2,S18S,S22S,Gmov5sigma,SimbadName,Skngal,zS,MTypeS,ClGalExgal,ClJetted,Gmag,Shaper,FlagOpt,FSpSNR,FSpBPS'
print('kept',len(O),flush=True); fail=[0]
def save(): json.dump(dict(O),open(F+'.t','w')); os.replace(F+'.t',F)
def one(r):
    if r['n'] in O: return
    try: O[r['n']]=vz('J/A+A/712/A171/dr2ml',r['ra'],r['dec'],3,C)
    except Bad: fail[0]+=1
with TP(2) as p:
    for k,_ in enumerate(p.map(one,Q)):
        if k%50==49: save(); print(k+1,len(O),'fail',fail[0],'empty',sum(not v for v in O.values()),flush=True)
save(); print('END',len(O),'fail',fail[0],'empty',sum(not v for v in O.values()))
