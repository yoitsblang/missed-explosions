# 2MASS and AllWISE for every quasar of the table
import json,os,sys,time; sys.path.insert(0,'DATA/edge'); from viz import viz; from concurrent.futures import ThreadPoolExecutor
O=json.load(open('nir.json')) if os.path.exists('nir.json') else {}
D=json.load(open('final.json'))
def one(o):
    k=str(o['_n'])
    if k in O: return
    r={}
    for c,cols,nm in (('II/246/out','Jmag,e_Jmag,Hmag,e_Hmag,Kmag,e_Kmag,Qflg','tm'),('II/328/allwise','W1mag,e_W1mag,W2mag,e_W2mag,W3mag,e_W3mag,W4mag,e_W4mag','wi')):
        for a in range(3):
            try: r[nm]=[list(x) for x in viz(c,o['ra'],o['dec'],2.5,cols)][:1]; break
            except Exception as e: time.sleep(3)
        else: return
    O[k]=r
with ThreadPoolExecutor(3) as ex:
    for i,_ in enumerate(ex.map(one,D)):
        if i%50==49: json.dump(O,open('nir.json','w')); print(i+1,flush=True)
json.dump(O,open('nir.json','w')); print('done',len(O))
