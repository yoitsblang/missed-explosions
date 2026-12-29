import json,sys,os,csv,io,time; sys.path.insert(0,'../lens'); from ned import ned; from concurrent.futures import ThreadPoolExecutor
N=json.load(open('race_res.json')); D=json.load(open('nedz.json')) if os.path.exists('nedz.json') else {}
S=[r for k in('new','open') for r in N[k] if r['id'] not in D]+[r for r in N['old'] if r['id'] not in D]
def one(r):
    for k in range(3):
        try: return r['id'],list(csv.reader(ned(r['ra'],r['dec'],4)))
        except Exception as e: time.sleep(5)
    return r['id'],None
with ThreadPoolExecutor(3) as ex:
    for i,v in ex.map(one,S):
        if v is not None: D[i]=v
json.dump(D,open('nedz.json','w')); print(len(S),'asked',len(D),'have')
