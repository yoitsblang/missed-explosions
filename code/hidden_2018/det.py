# per hole and per master picture: how many detections, how many negative, depth, dates, and the master's own dates -> det.json {oid:{"d":[[rfid,fid,sign,n,mag,first,last,ra,dec,distnr]],"r":{rfid:[field,start,end,nframes,magnr]}}}.  det.py <seconds> [oid file]
import sys,json,os,time; sys.path.append('F:/Clusters/nova/sn'); import altap,objs
P='F:/Clusters/nova/holes/'; f=P+'det.json'; O=json.load(open(f)) if os.path.exists(f) else {}
def run(T,lim,n=40):
    t0=time.time(); T=[o for o in T if o not in O]
    for k in range(0,len(T),n):
        if time.time()-t0>lim: print('time up',len(T)-k,'left'); break
        L=T[k:k+n]; q=','.join(f"'{o}'" for o in L)
        try:
            a=altap.q(f'SELECT oid,rfid,fid,isdiffpos,COUNT(*) AS n,AVG(magpsf) AS m,MIN(mjd) AS a,MAX(mjd) AS b,AVG(ra) AS ra,AVG("dec") AS de,AVG(distnr) AS dn FROM ztf.detection WHERE oid IN ({q}) GROUP BY oid,rfid,fid,isdiffpos',60)
            b=altap.q(f'SELECT oid,rfid,field,mjdstartref,mjdendref,nframesref,magnr FROM ztf.reference WHERE oid IN ({q})',60)
        except Exception as e: print(repr(e)[:200],flush=True); time.sleep(5); continue
        for o in L: O[o]=dict(d=[],r={})
        g=lambda x,r=4:round(float(x),r) if x else None
        for x in a: v=list(x.values()); O[v[0]]['d'].append([v[1],int(v[2]),int(v[3]),int(v[4]),g(v[5],3),g(v[6]),g(v[7]),g(v[8],6),g(v[9],6),g(v[10],3)])
        for x in b: v=list(x.values()); O[v[0]]['r'][v[1]]=[int(float(v[2])) if v[2] else None,g(v[3]),g(v[4]),int(float(v[5])) if v[5] else None,g(v[6],2)]
        json.dump(O,open(f+'.t','w')); os.replace(f+'.t',f); print(k+len(L),'of',len(T),round(time.time()-t0),'s',flush=True)
if __name__=='__main__': run(json.load(open(sys.argv[2])) if len(sys.argv)>2 else [x[0] for x in objs.off()],float(sys.argv[1]))
