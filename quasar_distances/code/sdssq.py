import json,urllib.request,urllib.parse,time,sys,csv,io,numpy as np
def ask(v,sql):
    u=f'https://skyserver.sdss.org/{v}/SkyServerWS/SearchTools/SqlSearch?'+urllib.parse.urlencode(dict(format='csv',cmd=sql))
    for k in range(4):
        try: t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=170).read().decode('utf8','replace')
        except Exception as e: t='ERR '+repr(e)[:80]
        if t.strip().startswith('#Table1'): return t.split('\n',1)[1]
        time.sleep(20)
    return 'ERR '+t[:300]
def near(T,v,tab,ra='plug_ra',de='plug_dec',cols='z,class,zwarning'):
    out=[]
    for i in range(0,len(T),20):
        w=' or '.join('(%s between %.5f and %.5f and %s between %.5f and %.5f)'%(ra,a-.0006/np.cos(np.radians(d)),a+.0006/np.cos(np.radians(d)),de,d-.0006,d+.0006) for _,a,d in T[i:i+20]); r=ask(v,f'select {ra} as ra,{de} as de,{cols} from {tab} where {w}')
        if r.startswith('ERR'): print(v,tab,i,r[:200]); continue
        for x in csv.DictReader(io.StringIO(r)):
            for n,a,d in T[i:i+20]:
                if abs(float(x['ra'])-a)*np.cos(np.radians(d))<.0007 and abs(float(x['de'])-d)<.0007: out.append((n,{k:x[k] for k in cols.split(',')}))
        time.sleep(4)
    return out
if __name__=='__main__':
    T=[('test1',201.7475,-4.1817),('test2',166.0267,-27.9011)]
    for v in('dr20','dr19'):
        for tab in('spAll','spAll_allepoch','spAll_epoch'): print(v,tab,near(T,v,tab)); time.sleep(4)
