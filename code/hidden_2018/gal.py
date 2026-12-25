# galaxies within 20" of a spot with shape and distance (Legacy Surveys DR9, then DR10 for the rest), in batches -> gal.json {oid:[[sep,type,ra,dec,shape_r,g,r,z,zphot,zstd,zspec,release]]}.  gal.py <seconds> <file [[oid,ra,dec]]>
import sys,json,os,time,csv,io,math; sys.path.append('F:/Clusters'); from dl import dl
P='F:/Clusters/nova/holes/'; f=P+'gal.json'; O=json.load(open(f)) if os.path.exists(f) else {}
def batch(L,T):
    s=dl(' union all '.join(f"(select '{o}' as oid,ls_id,type,ra,dec,shape_r,mag_g,mag_r,mag_z from {T}.tractor where q3c_radial_query(ra,dec,{a:.6f},{d:.6f},0.00556) and mag_r<23)" for o,a,d in L),50)
    if not s.startswith('oid'): print(T,s[:200].replace('\n',' '),flush=True); return None
    X=list(csv.DictReader(io.StringIO(s))); Z={}
    if X:
        z=dl(f"select ls_id,z_phot_median,z_phot_std,z_spec from {T}.photo_z where ls_id in ({','.join(x['ls_id'] for x in X)})",50)
        if not z.startswith('ls_id'): print(T,'z',z[:200].replace('\n',' '),flush=True); return None
        Z={r['ls_id']:r for r in csv.DictReader(io.StringIO(z))}
    D={o:(a,d) for o,a,d in L}; R={o:[] for o in D}
    for x in X:
        a,d=D[x['oid']]; q={**x,**Z.get(x['ls_id'],{})}; g=lambda k:float(q[k]) if q.get(k) not in(None,'','nan','NaN') and float(q[k])>-90 else None; ra,de=float(x['ra']),float(x['dec'])
        R[x['oid']].append([round(math.hypot((ra-a)*math.cos(math.radians(d)),de-d)*3600,2),x['type'],ra,de]+[g(k) for k in('shape_r','mag_g','mag_r','mag_z','z_phot_median','z_phot_std','z_spec')]+[T])
    return R
def run(L,lim,n=12):
    t0=time.time(); L=[l for l in L if l[0] not in O]
    for k in range(0,len(L),n):
        if time.time()-t0>lim: print('time up',len(L)-k,'left'); break
        Q=L[k:k+n]; R=batch(Q,'ls_dr9')
        if R is None: continue
        E=[l for l in Q if not any(x[8] is not None for x in R[l[0]])]
        if E:
            S=batch(E,'ls_dr10')
            if S is None: continue
            for o in S:
                if S[o]: R[o]=S[o]
        for o in R: O[o]=sorted(R[o])
        json.dump(O,open(f+'.t','w')); os.replace(f+'.t',f); print(k+len(Q),'of',len(L),round(time.time()-t0),'s',flush=True)
if __name__=='__main__': run([tuple(x) for x in json.load(open(sys.argv[2]))],float(sys.argv[1]))
