import gzip,re,json,base64,numpy as np,sys
h=open(sys.argv[1],encoding='utf8').read(); m=re.search(r'<script type="application/json"[^>]*>(.*?)</script>',h,re.S); J=json.loads(m.group(1)); found=[]
def dec(x):
    if isinstance(x,dict) and x.get('type')=='ndarray':
        a=x['array']
        if isinstance(a,list): return a
        b=base64.b64decode(a['data'] if isinstance(a,dict) else a)
        if b[:2]==b'\x1f\x8b': b=gzip.decompress(b)
        return np.frombuffer(b,dtype=x['dtype']).reshape(x['shape']) if x['dtype']!='object' else None
    if isinstance(x,list): return x
def walk(o):
    if isinstance(o,dict):
        if o.get('name')=='ColumnDataSource':
            d=o.get('attributes',{}).get('data',{}); E=d.get('entries') if isinstance(d,dict) else None
            if E: found.append({k:dec(v) for k,v in E})
        for v in o.values(): walk(v)
    elif isinstance(o,list): [walk(v) for v in o]
walk(J); n=0
for f in found: print({k:(getattr(v,'shape',None) or (len(v) if v is not None else None)) for k,v in f.items()} if len(f)<14 else list(f)[:20])
np.save('spec_found.npy',np.array(found,dtype=object),allow_pickle=True)
