# any OTHER ZTF object within 2" of each selected place?  (positive = seen as new light at the time)  -> pos.json {oid:[[other,sep,ndet,first,last,diffpos]]}
import sys,json,math,time,os; sys.path.append('F:/Clusters/nova/sn'); import altap
P='F:/Clusters/nova/holes/'; f=P+'pos.json'; O=json.load(open(f)) if os.path.exists(f) else {}; L=[x for x in json.load(open(P+'sel_pos.json')) if x[0] not in O]; t0=time.time(); R=2/3600
for k in range(0,len(L),15):
    if time.time()-t0>float(sys.argv[1]): print('time up',len(L)-k); break
    Q=L[k:k+15]; w=' OR '.join(f"(meanra BETWEEN {a-R/math.cos(math.radians(d)):.6f} AND {a+R/math.cos(math.radians(d)):.6f} AND meandec BETWEEN {d-R:.6f} AND {d+R:.6f})" for o,a,d in Q)
    try: r=altap.q(f"SELECT oid,meanra,meandec,ndet,firstmjd,lastmjd,diffpos FROM ztf.object WHERE {w}",60)
    except Exception as e: print(repr(e)[:150]); continue
    for o,a,d in Q: O[o]=[[x['oid'],round(math.hypot((float(x['meanra'])-a)*math.cos(math.radians(d)),float(x['meandec'])-d)*3600,2),int(x['ndet']),round(float(x['firstmjd']),1),round(float(x['lastmjd']),1),x['diffpos']] for x in r if x['oid']!=o and abs(float(x['meandec'])-d)<R and abs(float(x['meanra'])-a)*math.cos(math.radians(d))<R]
json.dump(O,open(f,'w')); print('have',len(O),'with another object',sum(bool(v) for v in O.values()),round(time.time()-t0),'s')
for o,v in O.items():
    p=[x for x in v if x[5]=='True']; 
    if p: print(o,p)
