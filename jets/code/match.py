import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,json,time,math,collections; sys.path.insert(0,'DATA/infall'); from spg import post
from concurrent.futures import ThreadPoolExecutor
L=[l.rstrip('\n').split('\t') for l in open('lac.tsv',encoding='utf8') if l.strip() and l[0]!='#']; H=L[0]; R=[dict(zip(H,[x.strip() for x in r])) for r in L[3:]]
f=lambda x: float(x) if x else None
for r in R: r['z']=f(r['z']) or 0; r['ra']=f(r['RACdeg']); r['dec']=f(r['DECdeg'])
print(len(R),'no z',collections.Counter(r['Class'] for r in R if not r['z']>0),'z',collections.Counter(r['Class'] for r in R if r['z']>0))
S=[r for r in R if r['ra'] is not None and -30<r['dec']<85]
OF=['sparcl_id','specid','ra','dec','redshift','redshift_err','redshift_warning','spectype','data_release','survey','program','specprimary']
def one(r):
    time.sleep(.35)
    d=1.6/3600; c=max(.05,math.cos(math.radians(r['dec']))); b=dict(outfields=OF,search=[['data_release','DESI-DR1'],['specprimary',True],['ra',r['ra']-d/c,r['ra']+d/c],['dec',r['dec']-d,r['dec']+d]])
    for a in range(4):
        try: q=post('find',dict(limit=10),b,t=60); break
        except Exception as e: er=str(e)[:100]; time.sleep(3*(a+1))
    else: return dict(r,err=er)
    rec=q[1:] if isinstance(q,list) else q.get('records',q); return dict(r,m=rec)
if __name__=='__main__':
    t0=time.time(); n=int(sys.argv[1]) if len(sys.argv)>1 else len(S); out=[]
    with ThreadPoolExecutor(1) as P:
        for i,o in enumerate(P.map(one,S[:n])):
            out.append(o)
            if i%100==99: print(i+1,sum(bool(x.get('m')) for x in out),sum('err' in x for x in out),round(time.time()-t0),'s',flush=True); json.dump(out,open('match.json','w'))
    json.dump(out,open('match.json','w')); print('done',len(out),'found',sum(bool(x.get('m')) for x in out),'without z',sum(bool(x.get('m')) and not x['z']>0 for x in out),'err',sum('err' in x for x in out),round(time.time()-t0),'s'); print([x['err'] for x in out if 'err' in x][:2]); print([x['m'][0] for x in out if x.get('m')][:2])
