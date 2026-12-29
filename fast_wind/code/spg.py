import re,json,urllib.request,urllib.parse,time,gzip
U='https://astrosparcl.datalab.noirlab.edu/api'; H={'User-Agent':'research script','Content-Type':'application/json','Accept-Encoding':'gzip'}
def post(p,q,body,t=150,v=0):
    for k in range(9):
        try:
            t0=time.time(); f=urllib.request.urlopen(urllib.request.Request(f'{U}/{p}/?{urllib.parse.urlencode(q)}',data=json.dumps(body).encode(),headers=H),timeout=t); r=f.read(); n=len(r); r=gzip.decompress(r) if f.headers.get('Content-Encoding')=='gzip' else r
            if v: print(p,n,len(r),round(time.time()-t0,1),'s')
            return json.loads(r)
        except urllib.error.HTTPError as e:
            if e.code==429:      # asked to slow down: wait as long as the server says, plus a bit
                m=re.search(r'in (\d+) second',e.read().decode('utf8','replace')); time.sleep(int(m.group(1))+3 if m else 60); err=e; continue
            if e.code<500: print(p,e.code,e.read()[:400]); raise
            err=e
        except Exception as e: err=e
        time.sleep(5+10*k)
    raise RuntimeError(repr(err))
