# every ZTF object (ALeRCE) that begins as MISSING light, lasts > 500 days, is not a star and has a steady difference brightness -> raw/<mjd>.csv.  resumable, one query at a time
import sys,os,time,csv; sys.path.append('F:/Clusters/nova/sn'); import altap
D='F:/Clusters/nova/holes/raw/'; os.makedirs(D,exist_ok=True); t0=time.time(); n=0; lim=float(sys.argv[1]); step=3
def one(a,b,depth=0):
    s=f"SELECT o.oid,o.meanra,o.meandec,o.ndet,o.firstmjd,o.lastmjd,o.sigmara,o.sigmadec,m.fid,m.ndet AS nf,m.magmedian,m.magsigma,m.magmin,m.magmax FROM ztf.object AS o JOIN ztf.magstat AS m ON o.oid=m.oid WHERE o.firstmjd>={a} AND o.firstmjd<{b} AND o.ndet>=15 AND o.deltajd>500 AND o.diffpos='False' AND o.stellar='False' AND m.ndet>=8 AND m.magsigma<0.25"
    try: return altap.q(s,90)
    except Exception as e:
        print(a,b,repr(e)[:120],flush=True); time.sleep(8)
        if depth>=2: return None
        m=(a+b)/2; x=one(a,m,depth+1); y=one(m,b,depth+1); return x+y if x is not None and y is not None else None
for a in range(58200,59400,step):
    f=D+f'{a}.csv'
    if os.path.exists(f): continue
    if time.time()-t0>lim: print('time up at',a); break
    r=one(a,a+step)
    if r is None: continue
    with open(f+'.tmp','w',newline='') as h:
        w=csv.writer(h); w.writerow('oid ra dec ndet first last sra sdec fid nf mag sig magmin magmax'.split()); [w.writerow(list(x.values())) for x in r]
    os.replace(f+'.tmp',f); n+=len(r); print(a,len(r),n,round(time.time()-t0),flush=True); time.sleep(.5)
print('END',flush=True)
