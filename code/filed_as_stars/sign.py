# alerts long after the flare: missing light (a hole, fine) or new light (then it is not a single flare)?  -> sr/sign.json {oid:[n_pos_during,n_neg_during,n_pos_after,n_neg_after,first,last]}
import sys,json,os,time,urllib.request; sys.path.append('F:/Clusters/nova/holes'); sys.path.append('F:/Clusters/nova/holes/sr'); import fsel
F='F:/Clusters/nova/holes/sr/sign.json'; O=json.load(open(F)) if os.path.exists(F) else {}; A=json.load(open('F:/Clusters/nova/holes/sr/alerce.json')); N=json.load(open('F:/Clusters/nova/holes/sr/fnames.json')) if os.path.exists('F:/Clusters/nova/holes/sr/fnames.json') else {}
for v in fsel.all():
    i=v['id']; tp=v['r'].get('tp')
    for q in A.get(i,[]):
        if q[4]>1.3 or q[0] in O: continue
        try: J=json.loads(urllib.request.urlopen(urllib.request.Request(f"https://api.alerce.online/ztf/v1/objects/{q[0]}/detections",headers={'User-Agent':'research script'}),timeout=60).read())
        except Exception as e: print(q[0],repr(e)[:80]); continue
        s=lambda f,g:sum(1 for d in J if f(d) and (d['isdiffpos']>0)==g); du=lambda d:tp-60<d['mjd']<tp+240; O[q[0]]=[s(du,True),s(du,False),s(lambda d:not du(d),True),s(lambda d:not du(d),False),len(J)]; json.dump(O,open(F,'w')); time.sleep(.3)
    for q in A.get(i,[]):
        if q[0] in O and O[q[0]][2]>0: print(N.get(i),i,q,'during +/-',O[q[0]][:2],'outside +/-',O[q[0]][2:4])
print(len(O),'during the flare as new light',sum(o[0]>0 for o in O.values()),'later as missing light',sum(o[3]>0 for o in O.values()))
