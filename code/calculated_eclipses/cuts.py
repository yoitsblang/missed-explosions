# TESS cutouts for every repeating star whose eclipse falls into an observed month (at most 4 per star, best known dates first)
import json; from tess import cut; import time
C=json.load(open('cat.json'));rep={str(s['id']) for s in json.load(open('fin.json'))}
for i,c in C.items():
    if i not in rep: continue
    n=0
    for j,s,T,e in sorted(c['tess'],key=lambda h:h[3]):
        if n>=4 or e>3: break
        try: cut(int(i),c['ra'],c['dec'],s);n+=1
        except Exception as x: print(i,s,str(x)[:80],flush=True);time.sleep(5)
print('CUTEND')
